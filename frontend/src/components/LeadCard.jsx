function LeadCard({

    lead,

    selected,

    onClick

}) {

    return (

        <div

            onClick={onClick}

            style={{

                border:

                    selected

                        ? "2px solid #1976d2"

                        : "1px solid #ddd",

                borderRadius: 10,

                padding: 15,

                marginBottom: 12,

                cursor: "pointer",

                background:

                    selected

                        ? "#eef5ff"

                        : "white"

            }}

        >

            <h3>

                Lead #{lead.id}

            </h3>

            <p>

                {lead.summary}

            </p>

            <span

                style={{

                    background: "#4caf50",

                    color: "white",

                    borderRadius: 20,

                    padding: "4px 10px",

                    fontSize: 12

                }}

            >

                {lead.status}

            </span>

        </div>

    );

}

export default LeadCard;