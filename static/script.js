// document.getElementById("btn-analyze").addEventListener("click", function () {
//     const text = document.getElementById("single-review").value.trim();

//     if (!text) {
//         alert("Tulis dulu ulasannya ya!");
//         return;
//     }

//     fetch("/predict", {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify({ text: text })
//     })
//     .then(res => res.json())
//     .then(data => {
//         updateSentimentUI(data.label, data.score);
//     })
//     .catch(err => console.error(err));
// });

function updateSentimentUI(label, score) {
    const emojiEl = document.getElementById("sentiment-emoji");
    const labelEl = document.getElementById("sentiment-label");
    const scoreEl = document.getElementById("sentiment-score");
    const descEl = document.getElementById("sentiment-description");

    let emoji = "";
    let desc = "";

    if (label === "positif") {
        emoji = "😊";
        desc = "Pelanggan menunjukkan kepuasan terhadap produk.";
    } else if (label === "negatif") {
        emoji = "😡";
        desc = "Pelanggan mengalami pengalaman kurang baik.";
    } else {
        emoji = "😐";
        desc = "Ulasan bernada netral, informatif tanpa emosi kuat.";
    }

    emojiEl.textContent = emoji;
    labelEl.textContent = label.toUpperCase();
    scoreEl.textContent = score.toFixed(2);
    descEl.textContent = desc;
}
function loadMetrics() {
  fetch("/metrics")
    .then(res => res.json())
    .then(data => {
      console.log("Metrics loaded:", data);

      document.getElementById("bar-positive").style.width = data.positive + "%";
      document.getElementById("bar-neutral").style.width = data.neutral + "%";
      document.getElementById("bar-negative").style.width = data.negative + "%";

      document.getElementById("val-positive").innerText = data.positive + "%";
      document.getElementById("val-neutral").innerText = data.neutral + "%";
      document.getElementById("val-negative").innerText = data.negative + "%";

    })
    .catch(err => console.error("Fetch error:", err));
}

document.addEventListener("DOMContentLoaded", loadMetrics);
