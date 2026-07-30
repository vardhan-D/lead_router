function LeadDetails({ lead }) {

    if (!lead) {

        return (

            <div
                style={{
                    padding: 30
                }}
            >
                <h2>Select a Lead</h2>

                <p>
                    Click a lead from the left panel.
                </p>
            </div>

        );

    }

    return (

        <div
            style={{
                marginBottom: 25
            }}
        >

            <h2>

                Lead #{lead.id}

            </h2>

            <hr />

            <p>

                <b>Status:</b>

                {" "}

                {lead.status}

            </p>

            <p>

                <b>Assigned To:</b>

                {" "}

                {lead.assigned_to || "Not Assigned"}

            </p>

            <p>

                <b>Summary</b>

            </p>

            <div
                style={{
                    background: "#f5f5f5",
                    padding: 15,
                    borderRadius: 10
                }}
            >
                {lead.summary}
            </div>

        </div>

    );

}

export default LeadDetails;