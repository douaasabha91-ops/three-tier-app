const API_URL = (location.hostname === 'localhost' || location.hostname === '127.0.0.1')
  ? 'http://localhost:5000/message'
  : '/api/message'; // optional if you set a reverse proxy, else keep compose hostname

async function fetchMessage() {
  const el = document.getElementById('message');
  el.classList.add('status');
  el.textContent = 'Loading...';
  try {
    // With Docker Compose networks, the backend hostname is "backend" and port 5000
    const res = await fetch('http://backend:5000/message');
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    el.classList.remove('status');
    el.textContent = data.text || '(Empty)';
  } catch (err) {
    el.classList.add('status');
    el.textContent = `Error fetching message: ${err.message}`;
  }
}

document.getElementById('refreshBtn').addEventListener('click', fetchMessage);
window.addEventListener('DOMContentLoaded', fetchMessage);