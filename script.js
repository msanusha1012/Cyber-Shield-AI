async function sendMessage() {
    const input = document.getElementById("message");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    // Show user message
    const userMessage = document.createElement("div");
    userMessage.className = "message user-message";
    userMessage.innerHTML = `
        <strong>You:</strong>
        <p>${message}</p>
    `;

    chatBox.appendChild(userMessage);

    input.value = "";

    // Show temporary message
    const loadingMessage = document.createElement("div");
    loadingMessage.className = "message bot-message";
    loadingMessage.innerHTML = `
        <strong>CyberShield AI:</strong>
        <p>Thinking...</p>
    `;

    chatBox.appendChild(loadingMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        // Replace "Thinking..." with AI response
        loadingMessage.innerHTML = `
            <strong>CyberShield AI:</strong>
            <p>${data.reply}</p>
        `;

    } catch (error) {
        console.error(error);

        loadingMessage.innerHTML = `
            <strong>CyberShield AI:</strong>
            <p>Sorry, I couldn't connect to the server.</p>
        `;
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


// Press Enter to send message
document.getElementById("message").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});