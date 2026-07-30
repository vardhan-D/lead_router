import { useEffect, useState } from "react";

import api from "./api";

import Header from "./components/Header";

import LeadList from "./components/LeadList";

import LeadDetails from "./components/LeadDetails";

import ChatPanel from "./components/ChatPanel";

function App() {

    const [leads,setLeads]=useState([]);

    const [selectedLead,setSelectedLead]=useState(null);

    const [messages,setMessages]=useState([]);

    useEffect(()=>{

        loadLeads();

    },[]);

    async function loadLeads(){

        try{

            const response=await api.get("/leads");

            setLeads(response.data);

        }

        catch(error){

            console.error(error);

        }

    }

    return(

        <div>

            <Header/>

            <div

                style={{

                    display:"flex",

                    height:"calc(100vh - 80px)"

                }}

            >

                <LeadList

                    leads={leads}

                    selectedLead={selectedLead}

                    setSelectedLead={setSelectedLead}

                    setMessages={setMessages}

                />

                <div

                    style={{

                        flex:1,

                        padding:25,

                        overflowY:"auto"

                    }}

                >

                    <LeadDetails

                        lead={selectedLead}

                    />

                    <ChatPanel

                        selectedLead={selectedLead}

                        messages={messages}

                        setMessages={setMessages}

                    />

                </div>

            </div>

        </div>

    );

}

export default App;