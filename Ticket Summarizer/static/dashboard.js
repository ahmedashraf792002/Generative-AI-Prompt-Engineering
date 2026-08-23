// Dashboard — fetches /api/stats and /api/history, renders stat cards,
// simple CSS bar charts, and a recent-tickets table. No chart library —
// bars are just divs sized by percentage, kept deliberately simple.

document.addEventListener("DOMContentLoaded", loadDashboard);

async function loadDashboard() {
  const [statsRes, historyRes] = await Promise.all([
    fetch("/api/stats"),
    fetch("/api/history"),
  ]);
  const stats = await statsRes.json();
  const historyItems = await historyRes.json();

  if (stats.total === 0) {
    document.getElementById("empty-state").hidden = false;
    return;
  }

  document.getElementById("dash-content").hidden = false;
  renderStats(stats);
  renderCategoryBars(stats.by_category, stats.total);
  renderUrgencyBars(stats.by_urgency, stats.total);
  renderHistoryTable(historyItems);
}

function renderStats(stats) {
  document.getElementById("stat-total").textContent = stats.total;
  document.getElementById("stat-grounded").textContent = stats.grounded;
  document.getElementById("stat-escalated").textContent = stats.escalated;
}

function renderCategoryBars(byCategory, total) {
  const el = document.getElementById("category-bars");
  el.innerHTML = "";
  const entries = Object.entries(byCategory).sort((a, b) => b[1] - a[1]);
  entries.forEach(([category, count]) => {
    const pct = Math.round((count / total) * 100);
    el.appendChild(makeBarRow(category, count, pct, ""));
  });
}

function renderUrgencyBars(byUrgency, total) {
  const el = document.getElementById("urgency-bars");
  el.innerHTML = "";
  const order = ["high", "medium", "low"];
  order.forEach((level) => {
    const count = byUrgency[level] || 0;
    const pct = total > 0 ? Math.round((count / total) * 100) : 0;
    el.appendChild(makeBarRow(level.toUpperCase(), count, pct, `urgency-${level}`));
  });
}

function makeBarRow(label, count, pct, fillClass) {
  const row = document.createElement("div");
  row.className = "bar-row";
  row.innerHTML = `
    <span class="bar-label">${escapeHtml(label)}</span>
    <span class="bar-track"><span class="bar-fill ${fillClass}" style="width:${pct}%"></span></span>
    <span class="bar-count">${count}</span>
  `;
  return row;
}

function renderHistoryTable(items) {
  const el = document.getElementById("history-table");
  el.innerHTML = "";

  if (items.length === 0) return;

  items.forEach((item) => {
    const row = document.createElement("div");
    row.className = "history-row";
    const urgency = (item.urgency || "low").toLowerCase();
    row.innerHTML = `
      <span class="history-id">${escapeHtml(item.ticket_id)}</span>
      <span class="history-summary">${escapeHtml(item.summary)}</span>
      <span class="history-category">${escapeHtml(item.category)}</span>
      <span class="history-urgency ${urgency}">${escapeHtml(urgency.toUpperCase())}</span>
      <span class="history-grounded ${item.grounded ? "yes" : "no"}">${item.grounded ? "GROUNDED" : "ESCALATED"}</span>
    `;
    el.appendChild(row);
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str == null ? "" : str;
  return div.innerHTML;
}
