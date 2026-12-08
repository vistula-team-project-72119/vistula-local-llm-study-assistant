const input = document.querySelector('#study-text');
const count = document.querySelector('#char-count');
const button = document.querySelector('#summarize-button');
const status = document.querySelector('#status');
const historyList = document.querySelector('#history-list');

input.addEventListener('input', () => { count.textContent = `${input.value.length.toLocaleString()} / 20,000 characters · minimum 30`; });
document.querySelector('#refresh-history').addEventListener('click', loadHistory);

async function checkApi() {
  const indicator = document.querySelector('.runtime');
  const label = document.querySelector('#runtime-label');
  try {
    const response = await fetch('/api/health');
    const data = await response.json();
    if (!response.ok) throw new Error();
    indicator.classList.add('online');
    label.textContent = 'API ready · model configured';
    document.querySelector('#model-name').textContent = data.model;
  } catch {
    indicator.classList.add('offline');
    label.textContent = 'API unavailable';
  }
}

button.addEventListener('click', async () => {
  status.className = 'status';
  status.textContent = '';
  button.disabled = true;
  button.textContent = 'Generating…';
  try {
    const response = await fetch('/api/summaries', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({text: input.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(typeof data.detail === 'string' ? data.detail : 'Please check the text and try again.');
    renderResult(data);
    status.textContent = 'Summary generated and saved to local history.';
    await loadHistory();
  } catch (error) {
    status.className = 'status error';
    status.textContent = error.message || 'Could not reach the application. Is the server running?';
  } finally {
    button.disabled = false;
    button.innerHTML = 'Generate study guide <span>↗</span>';
  }
});

function renderResult(item) {
  document.querySelector('#empty-result').classList.add('hidden');
  document.querySelector('#result-content').classList.remove('hidden');
  document.querySelector('#summary-text').textContent = item.summary;
  document.querySelector('#model-name').textContent = item.model;
  const list = document.querySelector('#key-points');
  list.replaceChildren(...item.key_points.map(point => { const li = document.createElement('li'); li.textContent = point; return li; }));
}

async function loadHistory() {
  try {
    const response = await fetch('/api/summaries?limit=10');
    if (!response.ok) throw new Error('History could not be loaded.');
    const data = await response.json();
    if (!data.items.length) { historyList.innerHTML = '<p class="history-empty">No saved summaries yet.</p>'; return; }
    historyList.replaceChildren(...data.items.map(item => {
      const card = document.createElement('article'); card.className = 'history-item';
      const content = document.createElement('div');
      const title = document.createElement('h4'); title.textContent = item.summary;
      const points = document.createElement('p'); points.textContent = `${item.key_points.length} key points · ${item.model}`;
      content.append(title, points);
      const meta = document.createElement('span'); meta.className = 'history-meta'; meta.textContent = new Date(item.created_at).toLocaleString();
      card.append(content, meta); return card;
    }));
  } catch (error) { historyList.innerHTML = `<p class="history-empty">${error.message}</p>`; }
}

checkApi();
loadHistory();
