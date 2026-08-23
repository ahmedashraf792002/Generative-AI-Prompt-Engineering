// Ticket Triage — frontend logic

const form = document.getElementById("triage-form");
const inputPanel = document.querySelector(".input-panel");
const resultPanel = document.getElementById("result-panel");
const loading = document.getElementById("loading");
const resultContent = document.getElementById("result-content");
const errorBox = document.getElementById("error-box");
const submitBtn = document.getElementById("submit-btn");
const resetBtn = document.getElementById("reset-btn");
const copyBtn = document.getElementById("copy-btn");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.hidden = true;

  const ticketText = document.getElementById("ticket_text").value.trim();
  if (!ticketText) {
    showError("Paste a support ticket first.");
    return;
  }

  submitBtn.disabled = true;
  inputPanel.style.opacity = "0.6";
  resultPanel.hidden = false;
  loading.hidden = false;
  resultContent.hidden = true;
  resultPanel.scrollIntoView({ behavior: "smooth", block: "start" });

  cycleLoadingText();

  try {
    const res = await fetch("/api/triage", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ticket_text: ticketText }),
    });
    const data = await res.json();

    if (!res.ok) {
      showError(data.error || "Something went wrong. Try again.");
      resultPanel.hidden = true;
      return;
    }

    renderResult(data);
  } catch (err) {
    showError("Couldn't reach the server. Is the Flask app running?");
    resultPanel.hidden = true;
  } finally {
    submitBtn.disabled = false;
    inputPanel.style.opacity = "1";
    loading.hidden = true;
  }
});

resetBtn.addEventListener("click", () => {
  resultPanel.hidden = true;
  resultContent.hidden = true;
  inputPanel.scrollIntoView({ behavior: "smooth", block: "start" });
});

copyBtn.addEventListener("click", () => {
  const replyText = document.getElementById("reply-text");
  replyText.select();
  navigator.clipboard.writeText(replyText.value).then(() => {
    copyBtn.textContent = "Copied";
    copyBtn.classList.add("copied");
    setTimeout(() => {
      copyBtn.textContent = "Copy";
      copyBtn.classList.remove("copied");
    }, 1500);
  });
});

function cycleLoadingText() {
  const steps = [
    "Extracting ticket details…",
    "Searching the knowledge base…",
    "Drafting a grounded reply…",
  ];
  let i = 0;
  const el = document.getElementById("loading-text");
  const interval = setInterval(() => {
    if (loading.hidden) { clearInterval(interval); return; }
    i = (i + 1) % steps.length;
    el.textContent = steps[i];
  }, 1200);
}

function showError(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}

function renderResult(data) {
  document.getElementById("stub-id").textContent = `#${data.ticket_id}`;
  document.getElementById("stub-summary").textContent = data.summary || "";

  const metaParts = [];
  if (data.customer_name) metaParts.push(data.customer_name);
  if (data.customer_email) metaParts.push(data.customer_email);
  document.getElementById("stub-meta").textContent = metaParts.join(" · ") || "No contact info extracted";

  document.getElementById("category-badge").textContent = data.category || "OTHER";

  const urgency = (data.urgency || "low").toLowerCase();
  const urgencyBadge = document.getElementById("urgency-badge");
  urgencyBadge.textContent = urgency.toUpperCase();
  urgencyBadge.className = `badge urgency-badge ${urgency}`;

  renderDetailList(data.key_details);
  renderGroundingBanner(data.grounded, data.kb_sources);

  document.getElementById("reply-text").value = data.suggested_reply || "";

  renderSources(data.kb_sources);

  resultContent.hidden = false;
}

function renderDetailList(details) {
  const el = document.getElementById("key-details");
  el.innerHTML = "";
  (details || []).forEach((d) => {
    const li = document.createElement("li");
    li.textContent = d;
    el.appendChild(li);
  });
  if (!details || details.length === 0) {
    const li = document.createElement("li");
    li.textContent = "No specific details extracted";
    li.style.opacity = "0.6";
    el.appendChild(li);
  }
}

function renderGroundingBanner(grounded, sources) {
  const banner = document.getElementById("grounding-banner");
  if (grounded && sources && sources.length > 0) {
    banner.className = "grounding-banner grounded";
    banner.innerHTML = `<span class="dot"></span> Reply grounded in ${sources.length} matching policy article${sources.length > 1 ? "s" : ""} from the knowledge base.`;
  } else {
    banner.className = "grounding-banner escalated";
    banner.innerHTML = `<span class="dot"></span> No matching policy found in the knowledge base — reply recommends escalating to a human agent instead of guessing.`;
  }
}

function renderSources(sources) {
  const block = document.getElementById("sources-block");
  const list = document.getElementById("sources-list");
  list.innerHTML = "";

  if (!sources || sources.length === 0) {
    block.hidden = true;
    return;
  }
  block.hidden = false;

  sources.forEach((s) => {
    const card = document.createElement("div");
    card.className = "source-card";
    card.innerHTML = `
      <span class="source-title">${escapeHtml(s.title)}</span>
      <span class="source-score">similarity ${s.similarity}</span>
    `;
    list.appendChild(card);
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}
