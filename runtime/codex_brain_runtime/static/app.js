const form = document.querySelector("#chat-form");
const input = document.querySelector("#message-input");
const messages = document.querySelector("#messages");
const statusEl = document.querySelector("#status");

const params = new URLSearchParams(window.location.search);
const token = params.get("token") || window.localStorage.getItem("codexBrainToken") || "";
if (token) {
  window.localStorage.setItem("codexBrainToken", token);
}

function addMessage(role, text, details) {
  const article = document.createElement("article");
  article.className = `message ${role}`;
  const para = document.createElement("p");
  para.textContent = text;
  article.appendChild(para);
  if (details) {
    const pre = document.createElement("pre");
    pre.textContent = details;
    article.appendChild(pre);
  }
  messages.appendChild(article);
  messages.scrollTop = messages.scrollHeight;
}

function summarize(payload) {
  const response = payload.response;
  const route = response.selected_route;
  return [
    `trace: ${payload.trace_id}`,
    `class: ${response.request_class}`,
    `route: ${route.selected_tier}/${route.reasoning_effort}`,
    `session log: ${payload.session_log}`,
    `routing log: ${response.routing_log || "none"}`,
    `artifacts: ${response.artifact_links.join(", ") || "none"}`,
    `confirmations: ${response.confirmation_prompts.join("; ") || "none"}`
  ].join("\n");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;

  addMessage("user", message);
  input.value = "";
  statusEl.textContent = "Routing";
  form.querySelector("button").disabled = true;

  try {
    const result = await fetch("/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Codex-Brain-Token": token
      },
      body: JSON.stringify({ message })
    });
    const payload = await result.json();
    if (!result.ok) {
      addMessage("assistant", "Request blocked.", JSON.stringify(payload, null, 2));
    } else {
      addMessage("assistant", payload.response.message, summarize(payload));
    }
  } catch (error) {
    addMessage("assistant", "Request failed.", String(error));
  } finally {
    statusEl.textContent = "Ready";
    form.querySelector("button").disabled = false;
    input.focus();
  }
});
