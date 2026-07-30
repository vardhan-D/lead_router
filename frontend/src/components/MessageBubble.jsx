function MessageBubble({ sender, text }) {

    const isUser = sender === "You";

    return (

        <div
            style={{
                display: "flex",
                justifyContent:
                    isUser
                        ? "flex-end"
                        : "flex-start",

                marginBottom: 15
            }}
        >

            <div
                style={{

                    background:
                        isUser
                            ? "#1976d2"
                            : "#ececec",

                    color:
                        isUser
                            ? "white"
                            : "black",

                    padding: 12,

                    borderRadius: 15,

                    maxWidth: "75%",

                    lineHeight: 1.5

                }}
            >

                <strong>

                    {sender}

                </strong>

                <br />

                {text}

            </div>

        </div>

    );

}

export default MessageBubble;