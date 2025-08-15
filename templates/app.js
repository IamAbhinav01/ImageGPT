const form = document.getElementById("composer");
const imageInput = document.getElementById("imageInput");
const previewArea = document.getElementById("previewArea");
const imgPreview = document.getElementById("imgPreview");
const removeImg = document.getElementById("removeImg");
const messages = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");
const promptInput = document.getElementById("promptInput");

let selectedFile = null;

imageInput.addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (!file) return;
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = () => {
        imgPreview.src = reader.result;
        previewArea.style.display = "flex";
    };
    reader.readAsDataURL(file);
});

removeImg.addEventListener("click", () => {
    selectedFile = null;
    imageInput.value = "";
    previewArea.style.display = "none";
    imgPreview.src = "";
});

function appendMessage(text, role = "bot") {
    const div = document.createElement("div");
    div.classList.add("msg", role === "user" ? "user" : "bot");

    if (role === "bot") {
        // Format the text for better readability
        const formattedText = text
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") // Bold text
        .replace(/^\s*[-•]\s+/gm, "• ") // Standardize bullet points
        .replace(/\n{2,}/g, "\n\n") // Standardize line breaks
        .split("\n")
        .map((line) => line.trim())
        .join("\n")
        .trim();

        div.innerHTML = formattedText;
    } else {
        div.textContent = text;
    }

    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const prompt = promptInput.value.trim();
    if (!prompt) return alert("Please enter a prompt.");

    appendMessage(prompt, "user");

    const placeholder = document.createElement("div");
    placeholder.classList.add("msg", "bot");
    placeholder.textContent = "Thinking...";
    messages.appendChild(placeholder);
    messages.scrollTop = messages.scrollHeight;

    const fd = new FormData();
    fd.append("prompt", prompt);
    if (selectedFile) fd.append("image", selectedFile);

    try {
        sendBtn.disabled = true;
        const res = await fetch("/ask", {method: "POST", body: fd});
        const data = await res.json();
        placeholder.remove();

        if (!res.ok) appendMessage("Error: " + (data.error || "Unknown error"));
        else appendMessage(data.answer, "bot");
    } catch (err) {
        placeholder.remove();
        appendMessage("Network error: " + err.message);
    } finally {
        sendBtn.disabled = false;
        promptInput.value = "";
    }
});
