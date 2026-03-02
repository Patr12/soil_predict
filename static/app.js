const form = document.getElementById("predict-form");
const resultsSection = document.getElementById("results-section");
const resultsGrid = document.getElementById("results-grid");
const statusMsg = document.getElementById("status-msg");
const btnPredict = document.getElementById("btn-predict");

async function checkStatus() {
  try {
    const r = await fetch("/api/status");
    const data = await r.json();
    if (data.models_ready) {
      statusMsg.textContent = `Models loaded (${data.targets.length} nutrients)`;
      statusMsg.className = "ready";
      btnPredict.disabled = false;
    } else {
      statusMsg.textContent = "Models not trained. Run: python -m src.train_model";
      statusMsg.className = "error";
      btnPredict.disabled = true;
    }
  } catch (e) {
    statusMsg.textContent = "Cannot reach API. Start server: uvicorn app:app --port 8000";
    statusMsg.className = "error";
    btnPredict.disabled = true;
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const lat = parseFloat(document.getElementById("lat").value);
  const lon = parseFloat(document.getElementById("lon").value);
  const depth = document.getElementById("depth").value ? parseFloat(document.getElementById("depth").value) : null;
  const date = document.getElementById("date").value || null;

  btnPredict.disabled = true;
  btnPredict.textContent = "Predicting...";

  try {
    const r = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ latitude: lat, longitude: lon, depth, date }),
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "Request failed");

    resultsGrid.innerHTML = Object.entries(data).map(([key, val]) => `
      <div class="nutrient-card">
        <div class="label">${key.replace("Target_", "")}</div>
        <div class="value">${typeof val === "number" ? val.toFixed(2) : val}</div>
      </div>
    `).join("");
    resultsSection.setAttribute("aria-hidden", "false");
    resultsSection.style.display = "block";
  } catch (err) {
    statusMsg.textContent = err.message || "Prediction failed";
    statusMsg.className = "error";
  }

  btnPredict.disabled = false;
  btnPredict.textContent = "Predict Nutrients";
});

// hook up submission button
const btnSubmit = document.getElementById("btn-submit");
const submitMsg = document.getElementById("submit-msg");
btnSubmit?.addEventListener("click", async () => {
  btnSubmit.disabled = true;
  submitMsg.textContent = "Generating file...";
  try {
    const r = await fetch("/api/submit", { method: "POST" });
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "failed");
    submitMsg.innerHTML = `Saved as <a href="/submission.csv" target="_blank">submission.csv</a>`;
  } catch (e) {
    submitMsg.textContent = e.message || "Submission failed";
  }
  btnSubmit.disabled = false;
});

checkStatus();
