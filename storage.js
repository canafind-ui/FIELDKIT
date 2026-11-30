/* ==========================================================================
   FIELDKIT SHARED — localStorage + formatting helpers (browser JS)
   Extracted 2026-11-29 from invoice-chaser / pdf-tools / trade-calculators /
   75-days. Pattern used by every live tool: one LS key per product
   ('canafind-<product>-v1'), one state object, save on every mutation.
   ========================================================================== */

function fkLoadState(lsKey, defaults){
  try {
    const raw = localStorage.getItem(lsKey);
    if(!raw) return defaults;
    const parsed = JSON.parse(raw);
    return Object.assign({}, defaults, parsed);
  } catch(e){ return defaults; }
}
function fkSaveState(lsKey, state){
  try { localStorage.setItem(lsKey, JSON.stringify(state)); } catch(e){}
}
function todayKey(){
  const d = new Date();
  return d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0');
}
function addDays(iso, n){
  const d = new Date(iso + 'T12:00:00'); d.setDate(d.getDate() + n);
  return d.toISOString().slice(0,10);
}
function daysBetween(a, b){
  return Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 86400000);
}
function fmtDate(iso){
  if(!iso) return '—';
  const d = new Date(iso + 'T12:00:00');
  return d.toLocaleDateString('en-CA', {year:'numeric', month:'short', day:'numeric'});
}
function money(n){
  return '$' + Number(n || 0).toLocaleString('en-CA', {minimumFractionDigits:2, maximumFractionDigits:2});
}
function escHtml(s){
  const d = document.createElement('div');
  d.textContent = s == null ? '' : String(s);
  return d.innerHTML;
}
function fmtSize(n){
  if(n < 1024) return n + ' B';
  if(n < 1024*1024) return (n/1024).toFixed(1) + ' KB';
  return (n/1024/1024).toFixed(2) + ' MB';
}
function downloadBytes(bytes, name, type){
  const blob = new Blob([bytes], {type: type || 'application/pdf'});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(()=>URL.revokeObjectURL(url), 4000);
}
