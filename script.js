const balanceEl = document.getElementById("balance");
const amountEl = document.getElementById("amount");
const addBtn = document.getElementById("add");
const spendBtn = document.getElementById("spend");
const clearBtn = document.getElementById("clear");
const historyEl = document.getElementById("history");

const STORAGE_KEY = "balance-app-v1";
const MAX_HISTORY = 50;


// money is stored as whole cents to avoid floating-point errors.

let state = load();

function load() {
    try {
        const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
        if (saved && Number.isInteger(saved.balanceCents) && Array.isArray(saved.history)) {
            return saved;
        }
    } catch (_) {
       // Storage unavailable or data corrupted:: fall through to defaults 
    }
    return { balanceCents: 0, history: [] };
}

function save() {
    try{
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (_) {
        // ignore (private mode, quota exceeded, etc.)
    }
}

function formatCents(cents) {
    return (cents / 100).toFixed(2);
}


function render() {
  balanceEl.textContent = formatCents(state.balanceCents);

  historyEl.innerHTML = "";
  if (state.history.length === 0) {
    const li = document.createElement("li");
    li.className = "empty";
    li.textContent = "No transactions yet.";
    historyEl.appendChild(li);
    return;
  }

  for (const item of state.history) {
    const li = document.createElement("li");
    li.className = item.type;

    const label = document.createElement("span");
    label.textContent =
      new Date(item.time).toLocaleString([], {
        dateStyle: "short",
        timeStyle: "short",
      });

    const amount = document.createElement("strong");
    amount.textContent =
      (item.type === "add" ? "+" : "−") + formatCents(item.cents);

    li.append(label, amount);
    historyEl.appendChild(li);
  }
}

function readAmountCents() {
  const value = parseFloat(amountEl.value);
  if (!Number.isFinite(value) || value <= 0) return null;
  return Math.round(value * 100);
}

function apply(type) {
  const cents = readAmountCents();
  if (cents === null) {
    amountEl.focus();
    return;
  }
  if (type === "spend" && cents > state.balanceCents) {
    alert("Insufficient balance.");
    return;
  }

  state.balanceCents += type === "add" ? cents : -cents;
  state.history.unshift({ type, cents, time: Date.now() }); // newest first
  state.history = state.history.slice(0, MAX_HISTORY);

  amountEl.value = "";
  amountEl.focus();
  save();
  render();
}

addBtn.addEventListener("click", () => apply("add"));
spendBtn.addEventListener("click", () => apply("spend"));

amountEl.addEventListener("keydown", (e) => {
  if (e.key === "Enter") apply("add");
});

clearBtn.addEventListener("click", () => {
  if (!confirm("Reset balance and clear history?")) return;
  state = { balanceCents: 0, history: [] };
  save();
  render();
});

render();