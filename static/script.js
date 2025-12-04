function addMessage(sender, text) {
    const win = document.getElementById("chat-window");
    const div = document.createElement("div");
    div.className = "message " + (sender === "You" ? "user" : "bot");
    div.innerHTML = `<span><strong>${sender}:</strong> ${text}</span>`;
    win.appendChild(div);
    win.scrollTop = win.scrollHeight;
}

async function sendMessage() {
    const input = document.getElementById("user-input");
    const text = input.value.trim();
    if (!text) return;

    addMessage("You", text);
    input.value = "";
    input.focus();

    try {
        const res = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: text })
        });

        const data = await res.json();
        addMessage("Bot", data.answer);
    } catch (err) {
        addMessage("Bot", "Error: could not reach the server.");
    }
}
