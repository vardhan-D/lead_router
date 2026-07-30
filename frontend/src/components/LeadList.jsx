import LeadCard from "./LeadCard";

function LeadList({

    leads,

    selectedLead,

    setSelectedLead,

    setMessages

}) {

    return (

        <div

            style={{

                width: "30%",

                borderRight: "1px solid #ddd",

                overflowY: "auto",

                padding: 20

            }}

        >

            <h2>

                Leads

            </h2>

            {

                leads.map(

                    (lead)=>(

                        <LeadCard

                            key={lead.id}

                            lead={lead}

                            selected={

                                selectedLead?.id===lead.id

                            }

                            onClick={()=>{

                                setSelectedLead(lead);

                                setMessages([]);

                            }}

                        />

                    )

                )

            }

        </div>

    );

}

export default LeadList;