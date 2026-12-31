const element = id => document.getElementById(id);
function render() {
  const budget = Number(element("budget").value);
  const method = element("method").value;
  const sorted = [...samples].sort((a,b) => a[method] - b[method] || a.id - b.id);
  const queue = sorted.slice(0, budget);
  const incorrect = row => row.actual !== row.predicted;
  const totalErrors = samples.filter(incorrect).length;
  const hits = queue.filter(incorrect).length;
  element("amount").value = budget + " / " + samples.length;
  element("hits").textContent = hits;
  element("left").textContent = totalErrors - hits;
  element("random").textContent = (budget * totalErrors / samples.length).toFixed(2);
  element("caption").textContent = "First " + Math.min(5,budget) + " of " + budget + " items in review order.";
  element("rows").replaceChildren();
  for (const item of queue.slice(0,5)) {
    const row = element("rows").insertRow();
    for (const value of [item.id, item.predicted, item.runner, item.actual]) {
      row.insertCell().textContent = value;
    }
    const result = row.insertCell();
    result.textContent = incorrect(item) ? "Error" : "Correct";
    if (incorrect(item)) result.className = "miss";
  }
}
element("method").addEventListener("change", render);
element("budget").addEventListener("input", render);
render();
