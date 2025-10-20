let history = JSON.parse(localStorage.getItem('commandHistory')) || [];

function runCommand() {
  const input = document.getElementById('command');
  const cmd = input.value.trim();
  if (!cmd) return;

  fetch('/execute', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ command: cmd })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById('output').textContent = data.output;
    history.push(cmd);
    localStorage.setItem('commandHistory', JSON.stringify(history));
    renderHistory();
    input.value = '';
  })
  .catch(err => {
    document.getElementById('output').textContent = '⚠️ Error executing command.';
    console.error('Command error:', err);
  });
}

function renderHistory() {
  const historyDiv = document.getElementById('history');
  historyDiv.innerHTML = '';
  history.forEach((cmd, i) => {
    const item = document.createElement('div');
    item.textContent = `${i + 1}: ${cmd}`;
    historyDiv.appendChild(item);
  });
}

function clearHistory() {
  history = [];
  localStorage.removeItem('commandHistory');
  renderHistory();
  document.getElementById('output').textContent = '🧹 History cleared.';
}

window.onload = () => {
  renderHistory();
  const input = document.getElementById('command');
  input.addEventListener('keydown', e => {
    if (e.key === 'Enter') runCommand();
  });
};
