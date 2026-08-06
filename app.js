async function enviarPregunta() {
    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");
    const pregunta = input.value.trim();

    if (!pregunta) return;

    // Mostrar mensaje del usuario
    chatBox.innerHTML += `<p><strong>Tú:</strong> ${pregunta}</p>`;
    input.value = "";

    try {
        const response = await fetch("http://127.0.0.1:8000/api/agente", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ pregunta: pregunta })
});

        const data = await response.json();
        chatBox.innerHTML += `<p><strong>Agente IA:</strong> ${data.respuesta}</p>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    } catch (error) {
        chatBox.innerHTML += `<p style="color:red;">Error al conectar con el asistente.</p>`;
    }
}