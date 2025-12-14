// frontend/app.js

const API_BASE = "http://127.0.0.1:5501/api/v1";

async function apiGet(path){ const r = await fetch(API_BASE + path); return r.json(); }
async function apiPost(path, body){
  const r = await fetch(API_BASE + path,{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify(body)
  });
  return r.json();
}

// Conti
async function loadConti(cf){
  const data = await apiGet(`/conti?cf=${encodeURIComponent(cf)}`);
  renderConti(Array.isArray(data) ? data : (data.items || []));
}

function renderConti(conti){
  const list = document.querySelector('#contiList');
  list.innerHTML = conti.length
    ? conti.map(c=>`
        <div class="conto">
          <div><b>${c.nConto}</b> — ${c.tipo||''}</div>
          <div>IBAN: ${c.iban||''}</div>
          <div>Saldo: <b>${Number(c.saldo||0).toFixed(2)} €</b></div>
          <div>Apertura: ${c.dataApertura||'—'}</div>
        </div>
      `).join('')
    : '<p>Nessun conto trovato</p>';
  syncAccountSelectors(conti);
}

function syncAccountSelectors(conti){
  const opts = conti.map(c=>`<option value="${c.nConto}">${c.nConto} — ${Number(c.saldo||0).toFixed(2)} €</option>`).join('');
  document.querySelector('#movAccount').innerHTML = opts;
}

// Movimenti
async function loadMovimenti(nConto){
  const tb = document.querySelector('#movTable tbody');
  if(!nConto){ tb.innerHTML = '<tr><td colspan="8">Seleziona un conto</td></tr>'; return; }

  const data  = await apiGet(`/movimenti/?nConto=${encodeURIComponent(nConto)}&limit=50`);
  const items = data.items || data.movimenti || (Array.isArray(data) ? data : []);
  tb.innerHTML = items.length ? items.map(m=>`
    <tr>
      <td>${m.id}</td>
      <td>${m.created_at || '—'}</td>
      <td>${(m.verso||'')}/${(m.categoria||'')}</td>
      <td>${m.canale||''}</td>
      <td>${m.stato||''}</td>
      <td>${m.descrizione||''}</td>
      <td>${m.contropartita||''}</td>
      <td class="amount ${(m.verso==='uscita')?'neg':'pos'}">
        ${(m.verso==='uscita'?'-':'+')} ${Number(m.importo||0).toFixed(2)} €
      </td>
    </tr>
  `).join('') : '<tr><td colspan="8">Nessun movimento</td></tr>';
}

//Eventi
document.querySelector('#btnRefreshMov')?.addEventListener('click', ()=>{
  const v = document.querySelector('#movAccount')?.value;
  if(v) loadMovimenti(v);
});

document.querySelector('#btnSetCF')?.addEventListener('click', async ()=>{
  const cf = (document.querySelector('#cfInput')?.value||'').trim();
  if(!cf) return;
  localStorage.setItem('cf', cf);
  await loadConti(cf);
  const first = document.querySelector('#movAccount')?.value;
  if(first) loadMovimenti(first);
});

document.addEventListener('DOMContentLoaded', async ()=>{
  const cf = (localStorage.getItem('cf')||'').trim();
  if(cf){
    await loadConti(cf);
    const first = document.querySelector('#movAccount')?.value;
    if(first) loadMovimenti(first);
  }
});
