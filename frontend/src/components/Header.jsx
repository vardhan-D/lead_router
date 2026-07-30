function Header() {
    return (
        <div
            style={{
                background: "#1976d2",
                color: "white",
                padding: "20px 30px",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                boxShadow: "0 2px 10px rgba(0,0,0,.2)"
            }}
        >
            <div>
                <h2 style={{ margin: 0 }}>
                    AI Lead Router CRM
                </h2>

                <small>
                    Intelligent Lead Management
                </small>
            </div>

            <div
                style={{
                    fontWeight: "bold",
                    fontSize: 18
                }}
            >
                🤖 AI Assistant
            </div>
        </div>
    );
}

export default Header;