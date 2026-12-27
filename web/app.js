const runButton = document.getElementById("run");
const sourceBox = document.getElementById("source");
const explainBox = document.getElementById("explain");
const outputBox = document.getElementById("output");

// Download a file that sits next to this page
async function download(name) {
  const response = await fetch(name);
  if (!response.ok) throw new Error(`Could not load ${name}`);
  return response;
}

// Start Python and give it our rule engine
async function loadEngine() {
  const python = await loadPyodide();
  const engine = await download("ruleengine.zip");
  python.unpackArchive(await engine.arrayBuffer(), "zip");
  python.runPython(await (await download("runner.py")).text());
  return python;
}

function runRules(python) {
  // Get the function defined in runner.py
  const evaluate = python.globals.get("evaluate");
  try {
    outputBox.textContent = evaluate(sourceBox.value, explainBox.checked);
  } catch (error) {
    outputBox.textContent = error.message;
  } finally {
    evaluate.destroy();
  }
}

async function start() {
  try {
    const python = await loadEngine();
    runButton.onclick = () => runRules(python);
    runButton.disabled = false;
    runButton.textContent = "Run";
    runRules(python);
  } catch (error) {
    runButton.textContent = "Failed to load";
    outputBox.textContent = error.message;
  }
}

start();
