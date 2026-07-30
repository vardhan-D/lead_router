import { useState } from "react";
import api from "../api";
import MessageBubble from "./MessageBubble";

function ChatPanel({

    selectedLead,

    messages,

    setMessages

}) {

    const [question, setQuestion] = useState("");

    const [loading, setLoading] = useState(false);

    async function askAI() {

        if (!selectedLead) return;
        if (question.trim() === "") return;
    
        const currentQuestion = question;
    
        setQuestion(""); // Clear immediately
    
        setMessages(prev => [
            ...prev,
            {
                sender: "You",
                text: currentQuestion
            }
        ]);
    
        setLoading(true);
    
        try {
    
            const response = await api.post("/chat", {
                lead_id: selectedLead.id,
                question: currentQuestion
            });
    
            setMessages(prev => [
                ...prev,
                {
                    sender: "AI",
                    text: response.data.answer
                }
            ]);
    
        } catch (err) {
    
            console.error(err);
    
        } finally {
    
            setLoading(false);
    
        }
    }

    return (

        <div>

            <h2>

                AI Assistant

            </h2>

            <div

                style={{

                    border: "1px solid #ddd",

                    borderRadius: 10,

                    height: 350,

                    overflowY: "auto",

                    padding: 15,

                    marginBottom: 15

                }}

            >

                {

                    messages.map(

                        (message,index)=>(

                            <MessageBubble

                                key={index}

                                sender={message.sender}

                                text={message.text}

                            />

                        )

                    )

                }

                {

                    loading && (

                        <p>

                            AI is thinking...

                        </p>

                    )

                }

            </div>

            <input

                value={question}

                onChange={

                    e=>setQuestion(

                        e.target.value

                    )

                }

                onKeyDown={

                    e=>{

                        if(e.key==="Enter"){

                            askAI();

                        }

                    }

                }

                placeholder="Ask anything..."

                style={{

                    width:"80%",

                    padding:12,

                    borderRadius:8

                }}

            />

            <button

                onClick={askAI}

                style={{

                    marginLeft:10,

                    padding:"12px 20px",

                    cursor:"pointer"

                }}

            >

                Send

            </button>

        </div>

    );

}

export default ChatPanel;