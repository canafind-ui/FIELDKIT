/* ==========================================================================
   FIELDKIT SHARED — click-through intro (CanaFind, 2026-11-29: "the web pages
   are all scroll down. Was thinking of a click thru — already the
   qualification but some knowledge of what they are getting." Fix, same
   day: "Its still a scroll. One page at a time with a button to continue
   a broken bar lighting as the steps are proceeded click thru.")

   TRUE one-page-at-a-time: each step is its own full screen (fixed
   overlay, viewport height, no page scroll behind it), a Continue button
   moves to the next step, and a segmented progress bar across the top
   lights up segment by segment as steps are completed.
     1. What it does — one screen, plain words, one visual.
     2. Quick qualifier — 2-3 tap-to-answer questions.
     3. What you get — their answers echoed back + Free vs Monthly,
        price + trial from the trial config (pricing.py — never hard-code).
     4. "Try it free" — drops into the tool, usable immediately.

   Skippable on every screen (Skip link + Escape), remembered in the
   tool's own localStorage state (state.ct); returning and premium users
   never see it. The tool page underneath is untouched — finishing or
   skipping removes the overlay and the tool is usable at once.
   No dark patterns: no countdowns, no fake urgency.

   Built on the onboard.js pattern so it can roll to every tool later.
   Prices/trials/URLs come from pricing.py via the trial config — the same
   object shape fkOnboard takes.

   Usage (per tool, alongside fkOnboard):
     const ct = fkClickThrough({
       state: S, save: save, isPremium: isPremium,
       hasUsed: function(){ return S.invoices.length > 0; },  // optional
       intro: { headline: '...', text: '...', visual: '<svg ...>' },
       questions: [
         { id: 'volume', q: 'How many invoices do you chase a month?',
           options: [ { value:'few', label:'A couple', echo:'a couple of invoices a month' }, ... ] }
       ],
       result: { echoLine: function(echoOf){ return 'You chase ' + echoOf('volume') + '...'; } },
       free: ['...', '...'], monthly: ['...', '...'],
       trial: { days: 14, price: '$14', label: 'Invoice Chaser Monthly', buyUrl: '...' },
       target: '#make',
       onDone: function(){ ... }   // optional; e.g. mark ob.welcomed
     });
     ct.init();

   State lives in state.ct = { seen, answers, step }.
   ========================================================================== */

function fkClickThrough(opts){
  const state = opts.state, save = opts.save;
  const isPremium = opts.isPremium || function(){ return false; };
  const hasUsed = opts.hasUsed || function(){ return false; };
  const intro = opts.intro || {};
  const questions = opts.questions || [];
  const result = opts.result || {};
  const freeList = opts.free || [];
  const monthlyList = opts.monthly || [];
  const trial = opts.trial || {};
  const target = opts.target || null;
  const onDone = opts.onDone || null;
  if(!state.ct) state.ct = { seen:false, answers:{}, step:0 };
  const ct = state.ct;
  if(!ct.answers) ct.answers = {};
  const TOTAL = 4; // intro, qualify, get, go
  let rootEl = null;   // cached overlay root (also keeps DOM stubs honest)
  let escWired = false;

  function esc(s){
    const d = document.createElement('div');
    d.textContent = s == null ? '' : String(s);
    return d.innerHTML;
  }
  function trialLine(){
    const days = trial.days || 0;
    const price = trial.price || '';
    return (days ? days + '-day free trial, then ' : '') + price + '/mo';
  }

  /* ---- overlay host + scroll lock ---- */
  function host(){
    if(rootEl) return rootEl;
    rootEl = document.getElementById('fkCtRoot');
    if(rootEl) return rootEl;
    rootEl = document.createElement('div');
    rootEl.id = 'fkCtRoot';
    if(document.body && document.body.appendChild) document.body.appendChild(rootEl);
    else {
      const m = document.querySelector('main');
      if(m && m.appendChild) m.appendChild(rootEl);
    }
    return rootEl;
  }
  function lockScroll(on){
    if(document.body && document.body.classList){
      if(on) document.body.classList.add('fkctlock');
      else document.body.classList.remove('fkctlock');
    }
  }

  /* ---- pure flow logic (Node-tested) ---- */
  function shouldShow(){
    return !isPremium() && !ct.seen && !hasUsed();
  }
  function optionFor(qid, value){
    const q = questions.find(x => x.id === qid);
    if(!q) return null;
    return (q.options || []).find(o => o.value === value) || null;
  }
  function echoOf(qid){
    const o = optionFor(qid, ct.answers[qid]);
    return o ? (o.echo || o.label) : '';
  }
  function allAnswered(){
    return questions.every(q => !!ct.answers[q.id]);
  }
  function buildEcho(){
    if(typeof result.echoLine === 'function') return result.echoLine(echoOf, ct.answers);
    const parts = questions.map(q => echoOf(q.id)).filter(Boolean);
    return parts.length ? 'You told us: ' + parts.join(' · ') + '.' : '';
  }
  function answer(qid, value){
    if(!optionFor(qid, value)) return false;
    ct.answers[qid] = value;
    save();
    render();
    return true;
  }
  function next(){
    if(ct.step === 1 && !allAnswered()) return false;
    if(ct.step >= TOTAL - 1) return false;
    ct.step += 1;
    save();
    render();
    return true;
  }
  function back(){
    if(ct.step <= 0) return false;
    ct.step -= 1;
    save();
    render();
    return true;
  }
  function finish(goToTool){
    ct.seen = true;
    save();
    const h = host();
    if(h) h.innerHTML = '';
    lockScroll(false);
    if(onDone) onDone();
    if(goToTool && target){
      const t = document.querySelector(target);
      if(t){
        t.scrollIntoView({behavior:'smooth', block:'start'});
        const first = t.querySelector('input, textarea, select, button');
        if(first) setTimeout(()=>{ try { first.focus({preventScroll:true}); } catch(e){} }, 450);
      }
    }
    return true;
  }
  function skip(){ return finish(false); }

  /* ---- rendering: one full screen per step ---- */
  function bar(){
    let out = '<div class="fkctbar" role="progressbar" aria-label="Getting started" aria-valuemin="1" aria-valuemax="' +
      TOTAL + '" aria-valuenow="' + (ct.step + 1) + '">';
    for(let i = 0; i < TOTAL; i++){
      out += '<span class="fkctseg' + (i < ct.step ? ' on' : (i === ct.step ? ' now' : '')) + '"></span>';
    }
    return out + '</div>';
  }
  function head(){
    return '<div class="fkcthead"><span class="fkctstep">Step ' + (ct.step + 1) + ' of ' + TOTAL + '</span>' +
      '<button class="fkctskip" id="fkCtSkip" type="button">Skip — go straight to the tool</button></div>';
  }
  function nav(nextDisabled){
    return '<div class="fkctnav">' +
      (ct.step > 0 ? '<button class="btn ghost fkctback" id="fkCtBack" type="button">← Back</button>' : '') +
      '<button class="btn fkctnext" id="fkCtNext" type="button"' + (nextDisabled ? ' disabled' : '') + '>Continue →</button></div>';
  }
  function screenIntro(){
    return '<div class="fkcttitle">' + esc(intro.headline || '') + '</div>' +
      (intro.visual ? '<div class="fkctvisual">' + intro.visual + '</div>' : '') +
      '<p class="fkcttext">' + esc(intro.text || '') + '</p>';
  }
  function screenQualify(){
    let out = '<div class="fkcttitle">Two quick taps</div>';
    questions.forEach(q => {
      out += '<div class="fkctq">' + esc(q.q) + '</div><div class="fkctopts">';
      (q.options || []).forEach(o => {
        out += '<button type="button" class="fkctopt' + (ct.answers[q.id] === o.value ? ' sel' : '') +
          '" data-q="' + esc(q.id) + '" data-v="' + esc(o.value) + '">' + esc(o.label) + '</button>';
      });
      out += '</div>';
    });
    return out;
  }
  function listHtml(items){
    return '<ul>' + items.map(i => '<li>' + esc(i) + '</li>').join('') + '</ul>';
  }
  function screenGet(){
    const buy = trial.buyUrl
      ? '<a href="' + trial.buyUrl + '">Start free trial</a>'
      : '<a href="#plans">See Monthly</a>';
    return '<div class="fkcttitle">Here\'s what you get</div>' +
      '<p class="fkctecho">' + esc(buildEcho()) + '</p>' +
      '<div class="fkctcols">' +
        '<div class="fkctcol"><h4>Free</h4>' + listHtml(freeList) + '</div>' +
        '<div class="fkctcol paid"><h4>' + esc(trial.label || 'Monthly') + '</h4>' + listHtml(monthlyList) +
        '<p class="fkcttrial"><strong>' + esc(trialLine()) + '</strong> · cancel anytime.<br>' + buy + '</p></div>' +
      '</div>';
  }
  function screenGo(){
    return '<div class="fkcttitle">' + esc((opts.go && opts.go.headline) || 'You\'re set.') + '</div>' +
      '<p class="fkcttext">' + esc((opts.go && opts.go.text) || 'No sign-up. Your data stays on this device.') + '</p>';
  }
  function render(){
    const h = host();
    if(!h) return;
    const screens = [screenIntro, screenQualify, screenGet, screenGo];
    const step = Math.min(ct.step, TOTAL - 1);
    const footer = step === TOTAL - 1
      ? '<div class="fkctnav"><button class="btn ghost fkctback" id="fkCtBack" type="button">← Back</button>' +
        '<button class="btn fkctgo" id="fkCtGo" type="button">Try it free →</button></div>'
      : nav(step === 1 && !allAnswered());
    h.innerHTML =
      '<div class="fkctscreen" role="dialog" aria-modal="true" aria-label="Getting started">' +
        '<div class="fkctwrap">' + bar() + head() +
          '<div class="fkctbody"><div class="fkctcontent">' + screens[step]() + '</div></div>' +
          footer +
        '</div></div>';
    const s = document.getElementById('fkCtSkip');
    if(s) s.addEventListener('click', skip);
    const n = document.getElementById('fkCtNext');
    if(n) n.addEventListener('click', next);
    const b = document.getElementById('fkCtBack');
    if(b) b.addEventListener('click', back);
    const g = document.getElementById('fkCtGo');
    if(g) g.addEventListener('click', ()=>finish(true));
    if(h.querySelectorAll){
      h.querySelectorAll('.fkctopt').forEach(btn => {
        btn.addEventListener('click', ()=>answer(btn.getAttribute('data-q'), btn.getAttribute('data-v')));
      });
    }
    const f = document.getElementById('fkCtNext') || document.getElementById('fkCtGo');
    if(f && f.focus){ try { f.focus({preventScroll:true}); } catch(e){} }
  }
  function init(){
    if(!shouldShow()) return;
    host();
    if(document.addEventListener && !escWired){
      escWired = true;
      document.addEventListener('keydown', function(e){
        if(e && (e.key === 'Escape' || e.keyCode === 27) && !ct.seen) skip();
      });
    }
    lockScroll(true);
    ct.step = 0;
    render();
  }

  return { init, next, back, answer, skip, finish, shouldShow, buildEcho, allAnswered,
           step: function(){ return ct.step; }, total: TOTAL };
}
