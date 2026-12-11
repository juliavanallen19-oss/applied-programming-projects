// ---------- A. Clock + greeting ----------

const clockEl = document.getElementById("clock");
const greetingEl = document.getElementById("greeting");

function getGreeting(hour) {
  if (hour >= 5 && hour < 12) return "Good morning";
  if (hour >= 12 && hour < 18) return "Good afternoon";
  return "Good evening";
}

function updateClock() {
  const now = new Date();
  const hh = String(now.getHours()).padStart(2, "0");
  const mm = String(now.getMinutes()).padStart(2, "0");
  clockEl.textContent = `${hh}:${mm}`;
  greetingEl.textContent = getGreeting(now.getHours());
}

updateClock();
setInterval(updateClock, 1000);

// ---------- B. Custom background (drag & drop) ----------

function applyBackground(dataUrl) {
  document.body.style.backgroundImage = `url("${dataUrl}")`;
}

chrome.storage.local.get("background", ({ background }) => {
  if (background) applyBackground(background);
});

// Without preventDefault on dragover, the browser would open the file instead.
document.addEventListener("dragover", (event) => {
  event.preventDefault();
  document.body.classList.add("dragging");
});

document.addEventListener("dragleave", (event) => {
  if (event.relatedTarget === null) document.body.classList.remove("dragging");
});

document.addEventListener("drop", (event) => {
  event.preventDefault();
  document.body.classList.remove("dragging");

  const file = event.dataTransfer.files[0];
  if (!file || !file.type.startsWith("image/")) return; // B5: ignore non-images

  const reader = new FileReader();
  reader.onload = () => {
    applyBackground(reader.result);
    chrome.storage.local.set({ background: reader.result });
  };
  reader.readAsDataURL(file);
});

// ---------- C. Daily focus ----------

const promptEl = document.getElementById("focus-prompt");
const inputEl = document.getElementById("focus-input");
const savedEl = document.getElementById("focus-saved");
const textEl = document.getElementById("focus-text");

function todayString() {
  const d = new Date();
  const mm = String(d.getMonth() + 1).padStart(2, "0");
  const dd = String(d.getDate()).padStart(2, "0");
  return `${d.getFullYear()}-${mm}-${dd}`;
}

function showPrompt(prefill = "") {
  inputEl.value = prefill;
  savedEl.hidden = true;
  promptEl.hidden = false;
  inputEl.focus();
}

function showSaved(text) {
  textEl.textContent = text;
  promptEl.hidden = true;
  savedEl.hidden = false;
}

chrome.storage.local.get("focus", ({ focus }) => {
  // C5: a focus from an earlier day counts as not set
  if (focus && focus.date === todayString() && focus.text) {
    showSaved(focus.text);
  } else {
    showPrompt();
  }
});

inputEl.addEventListener("keydown", (event) => {
  if (event.key !== "Enter") return;
  const text = inputEl.value.trim();

  if (!text) {
    // C6: never save empty text. If a focus existed, empty means "clear it" (C4).
    chrome.storage.local.remove("focus");
    return;
  }

  chrome.storage.local.set({ focus: { text, date: todayString() } });
  showSaved(text);
});

// C4: click the saved focus to edit or clear it
textEl.addEventListener("click", () => showPrompt(textEl.textContent));
