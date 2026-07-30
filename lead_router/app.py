"""HTTP entry point for incoming leads."""

from __future__ import annotations
from flask_cors import CORS
from chat import ask_ai

import importlib.machinery
import importlib.util
import sys
from pathlib import Path
from typing import Any


def _load_flask() -> tuple[Any, Any, Any]:
    """Load the installed Flask package despite this file being named flask.py."""
    this_directory = Path(__file__).resolve().parent

    search_paths = [
        path
        for path in sys.path
        if Path(path or ".").resolve() != this_directory
    ]

    spec = importlib.machinery.PathFinder.find_spec(
        "flask",
        search_paths,
    )

    if spec is None or spec.loader is None:
        raise RuntimeError(
            "Flask is not installed. Run: pip install Flask"
        )

    module = importlib.util.module_from_spec(spec)
    sys.modules["flask"] = module
    spec.loader.exec_module(module)

    return (
        module.Flask,
        module.jsonify,
        module.request,
    )


Flask, jsonify, request = _load_flask()

from functions import (
    process_lead,
    get_all_leads,
    get_lead,
    update_status,
    delete_lead,
)

app = Flask(__name__)

CORS(app)

@app.get("/")
def home():
    return "HELLO FROM MY APP"

@app.get("/health")
def health_check():
    return jsonify({"status": "ok"})


@app.post("/leads")
def receive_lead():
    """Receive a lead."""

    lead = request.get_json(silent=True)

    if not isinstance(lead, dict):
        return jsonify(
            {"error": "Request body must be a JSON object."}
        ), 400

    try:
        result = process_lead(lead)

    except ValueError as error:
        return jsonify(
            {"error": str(error)}
        ), 400

    except RuntimeError as error:
        app.logger.exception("Lead processing failed")
        return jsonify(
            {"error": str(error)}
        ), 503

    except Exception:
        app.logger.exception("Unexpected lead processing error")
        return jsonify(
            {"error": "Unable to process lead."}
        ), 500

    return jsonify(
        {
            "status": "processed",
            "result": result,
        }
    ), 200


@app.get("/leads")
def list_leads():

    leads = get_all_leads()

    return jsonify(leads)


@app.get("/leads/<int:lead_id>")
def lead_details(lead_id):

    lead = get_lead(lead_id)

    if lead is None:
        return jsonify(
            {"error": "Lead not found"}
        ), 404

    return jsonify(lead)


@app.patch("/leads/<int:lead_id>")
def change_status(lead_id):

    body = request.get_json(silent=True)

    if not body or "status" not in body:
        return jsonify(
            {"error": "status is required"}
        ), 400

    success = update_status(
        lead_id,
        body["status"],
    )

    if not success:
        return jsonify(
            {"error": "Lead not found"}
        ), 404

    return jsonify(
        {"message": "Status updated"}
    )


@app.delete("/leads/<int:lead_id>")
def remove_lead(lead_id):

    success = delete_lead(lead_id)

    if not success:
        return jsonify(
            {"error": "Lead not found"}
        ), 404

    return jsonify(
        {"message": "Lead deleted"}
    )

@app.post("/chat")
def chat():

    body = request.get_json()

    lead_id = body.get("lead_id")

    question = body.get("question")

    if not lead_id or not question:

        return jsonify(
            {
                "error": "lead_id and question required"
            }
        ),400

    answer = ask_ai(
        lead_id,
        question
    )

    return jsonify(
        {
            "answer": answer
        }
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True,
    )

