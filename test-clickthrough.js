/* Node test — FieldKit click-through intro (clickthrough.js).
   Run: node test-clickthrough.js
   Verifies: full-screen overlay one page at a time with a segmented
   progress bar that lights up per step; Continue button moves on;
   shows on first visit only; premium / returning / already-used users
   never see it; qualifier blocks Continue until answered; answers echo
   back on the "what you get" screen; price + trial come from the trial
   config; skip/finish mark seen, clear the overlay and unlock scroll;
   back navigation; finish(true) scrolls to the tool. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const src = fs.readFileSync(path.join(__dirname, 'clickthrough.js'), 'utf8');

/* Minimal DOM stub (same shape as test-onboard.js, plus body/classList). */
function makeEl(tag){
  const classes = new Set();
  const el = {
    tagName: (tag || 'div').toUpperCase(), children: [], _html: '', id: '', className: '',
    listeners: {}, removed: false, scrolled: false, focused: false, _attrs: {},
    set innerHTML(v){ this._html = v; },
    get innerHTML(){ return this._html; },
    classList: {
      add(c){ classes.add(c); }, remove(c){ classes.delete(c); }, contains(c){ return classes.has(c); },
    },
    appendChild(c){ this.children.push(c); if(c.id && this._doc) this._doc._byId[c.id] = c; return c; },
    insertAdjacentElement(pos, c){ this.children.push(c); return c; },
    addEventListener(ev, fn){ this.listeners[ev] = fn; },
    remove(){ this.removed = true; },
    scrollIntoView(){ this.scrolled = true; },
    focus(){ this.focused = true; },
    closest(){ return null; },
    querySelector(sel){ return this._firstInput || null; },
    querySelectorAll(){ return []; },
    setAttribute(k, v){ this._attrs[k] = v; },
    getAttribute(k){ return this._attrs[k] != null ? this._attrs[k] : null; },
  };
  return el;
}
function makeDoc(){
  const byId = {};
  const doc = {
    _byId: byId,
    createElement: makeEl,
    getElementById(id){ return byId[id] || null; },
    querySelector(sel){
      if(sel === 'main'){ if(!byId.main) byId.main = makeEl('main'); return byId.main; }
      if(sel === '#make'){ return byId.make || null; }
      return null;
    },
    register(id, el){ el.id = id; byId[id] = el; return el; },
    addEventListener(ev, fn){ (this._listeners = this._listeners || {})[ev] = fn; },
  };
  const origCreate = doc.createElement;
  doc.createElement = (tag)=>{
    const el = origCreate(tag);
    el._doc = doc;
    let tc = '';
    Object.defineProperty(el, 'textContent', {
      get(){ return tc; },
      set(v){ tc = String(v); el._html = tc.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    });
    return el;
  };
  doc.body = makeEl('body'); doc.body._doc = doc;
  return doc;
}
function freshCtx(doc){
  return vm.createContext({ document: doc, console, setTimeout: (fn)=>{ fn(); return 0; } });
}
function load(ctx){
  vm.runInContext(src + '\n;globalThis.__fk = { fkClickThrough };', ctx);
  return ctx.__fk.fkClickThrough;
}
function segs(html){
  return {
    on: (html.match(/fkctseg on/g) || []).length,
    now: (html.match(/fkctseg now/g) || []).length,
    total: (html.match(/fkctseg/g) || []).length,
  };
}

let pass = 0, fail = 0;
function ok(cond, label){
  if(cond){ pass++; console.log('  ok  ' + label); }
  else { fail++; console.log('  FAIL ' + label); }
}

const BASE = {
  intro: { headline: 'Get paid without the awkward chase.', text: 'Make the invoice, get the reminders written for you.', visual: '<svg></svg>' },
  questions: [
    { id: 'volume', q: 'How many invoices do you chase in a month?', options: [
      { value: 'few', label: 'A couple', echo: 'a couple of invoices a month' },
      { value: 'many', label: '10 or more', echo: '10 or more invoices a month' } ] },
    { id: 'method', q: 'How do you follow up when payment is late?', options: [
      { value: 'hand', label: 'Text or email, by hand', echo: 'by text or email, one at a time' },
      { value: 'slide', label: 'I usually let it slide', echo: '— mostly, it slides' } ] },
  ],
  result: { echoLine: function(echoOf){ return 'You chase ' + echoOf('volume') + ', ' + echoOf('method') + '. The follow-ups get written for you.'; } },
  free: ['Clean invoice PDFs', 'Up to 3 active invoices'],
  monthly: ['Unlimited active invoices', 'Saved client book'],
  trial: { days: 14, price: '$14', label: 'Invoice Chaser Monthly', buyUrl: 'https://canafind.gumroad.com/l/kgaalh?wanted=true' },
  target: '#make',
  go: { headline: "You're set.", text: 'Your first invoice takes about a minute.' },
};

console.log('First visit — full-screen step 1, segmented bar, Continue, scroll locked');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = {}; let saves = 0;
  const ct = fkClickThrough(Object.assign({}, BASE, { state, save: ()=>saves++, isPremium: ()=>false, hasUsed: ()=>false }));
  ok(ct.shouldShow() === true, 'shouldShow on first visit');
  ct.init();
  const host = doc.getElementById('fkCtRoot');
  ok(!!host, 'overlay root created');
  ok(host.innerHTML.includes('fkctscreen'), 'renders as a full screen');
  ok(host.innerHTML.includes('Get paid without the awkward chase.'), 'screen 1 headline renders');
  ok(host.innerHTML.includes('Step 1 of 4'), 'progress shows step 1 of 4');
  const s0 = segs(host.innerHTML);
  ok(s0.total === 4 && s0.now === 1 && s0.on === 0, 'bar: 4 segments, current lit, none completed yet');
  ok(host.innerHTML.includes('aria-valuenow="1"'), 'progressbar value = step 1');
  ok(host.innerHTML.includes('Continue'), 'Continue button present');
  ok(host.innerHTML.includes('Skip — go straight to the tool'), 'skip present on screen 1');
  ok(doc.body.classList.contains('fkctlock') === true, 'page scroll locked behind the flow');
  ok(state.ct && state.ct.seen === false, 'not marked seen until finished/skipped');
}

console.log('Qualifier — Continue blocked until both answered; bar lights per step');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = {};
  const ct = fkClickThrough(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false }));
  ct.init();
  const host = doc.getElementById('fkCtRoot');
  ok(ct.next() === true && ct.step() === 1, 'intro -> qualifier');
  const s1 = segs(host.innerHTML);
  ok(s1.on === 1 && s1.now === 1, 'bar: step 1 lit complete, step 2 current');
  ok(host.innerHTML.includes('How many invoices do you chase'), 'question 1 renders');
  ok(host.innerHTML.includes('disabled'), 'Continue disabled before answers');
  ok(ct.next() === false && ct.step() === 1, 'Continue blocked while unanswered');
  ok(ct.answer('volume', 'many') === true, 'answer volume accepted');
  ok(ct.next() === false, 'still blocked with one unanswered');
  ok(ct.answer('method', 'bogus') === false, 'unknown option rejected');
  ok(ct.answer('method', 'hand') === true, 'answer method accepted');
  ok(ct.allAnswered() === true, 'all answered');
  ok(host.innerHTML.includes('sel'), 'selected option marked');
  ok(!host.innerHTML.includes('disabled'), 'Continue enabled once answered');
  ok(ct.next() === true && ct.step() === 2, 'qualifier -> what you get');
  const s2 = segs(host.innerHTML);
  ok(s2.on === 2 && s2.now === 1, 'bar: two segments lit, third current');
}

console.log('What you get — answers echoed, free vs Monthly, trial from config');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = { ct: { seen: false, answers: { volume: 'many', method: 'hand' }, step: 2 } };
  const ct = fkClickThrough(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false }));
  ok(ct.buildEcho() === 'You chase 10 or more invoices a month, by text or email, one at a time. The follow-ups get written for you.', 'echo composes from answers');
  ct.init(); ct.next(); ct.next(); // init resets to 0; walk to screen 3
  const host = doc.getElementById('fkCtRoot');
  ok(ct.step() === 2, 'on what-you-get screen');
  ok(host.innerHTML.includes('You chase 10 or more invoices a month'), 'echo rendered');
  ok(host.innerHTML.includes('Up to 3 active invoices'), 'free list rendered');
  ok(host.innerHTML.includes('Unlimited active invoices'), 'monthly list rendered');
  ok(host.innerHTML.includes('14-day free trial, then $14/mo'), 'trial + price from config');
  ok(host.innerHTML.includes('wanted=true'), 'checkout link straight to checkout');
  ok(ct.next() === true && ct.step() === 3, 'get -> go screen');
  const s3 = segs(host.innerHTML);
  ok(s3.on === 3 && s3.now === 1, 'bar: three segments lit on final step');
  ok(host.innerHTML.includes('Try it free'), 'Try it free on final screen');
  ok(ct.next() === false, 'no screen past the end');
  ok(ct.back() === true && ct.step() === 2, 'back navigation works');
  const sBack = segs(host.innerHTML);
  ok(sBack.on === 2 && sBack.now === 1, 'bar un-lights on back');
}

console.log('Finish — remembered, overlay cleared, scroll unlocked, scrolls to tool');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = {}; let doneCalls = 0;
  const make = doc.register('make', makeEl('div'));
  const input = makeEl('input'); make._firstInput = input;
  const ct = fkClickThrough(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false, onDone: ()=>doneCalls++ }));
  ct.init();
  const host = doc.getElementById('fkCtRoot');
  ct.finish(true);
  ok(state.ct.seen === true, 'seen marked on finish');
  ok(host.innerHTML === '', 'overlay cleared on finish');
  ok(doc.body.classList.contains('fkctlock') === false, 'scroll unlocked on finish');
  ok(make.scrolled === true, 'scrolled to the tool');
  ok(input.focused === true, 'first input focused');
  ok(doneCalls === 1, 'onDone called once');
  ok(ct.shouldShow() === false, 'returning user goes straight to the tool');
}
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = {};
  const ct = fkClickThrough(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false }));
  ct.init();
  const host = doc.getElementById('fkCtRoot');
  ct.skip();
  ok(state.ct.seen === true && host.innerHTML === '', 'skip marks seen and clears overlay');
  ok(doc.body.classList.contains('fkctlock') === false, 'scroll unlocked on skip');
}

console.log('Never shown — premium, returning, already-used');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const premium = fkClickThrough(Object.assign({}, BASE, { state: {}, save: ()=>{}, isPremium: ()=>true, hasUsed: ()=>false }));
  premium.init();
  ok(doc.getElementById('fkCtRoot') === null, 'premium user sees nothing (no overlay)');
  ok(doc.body.classList.contains('fkctlock') === false, 'premium user scroll never locked');
  const returning = fkClickThrough(Object.assign({}, BASE, { state: { ct: { seen: true, answers: {}, step: 0 } }, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false }));
  returning.init();
  ok(doc.getElementById('fkCtRoot') === null, 'returning user sees nothing');
  const used = fkClickThrough(Object.assign({}, BASE, { state: {}, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>true }));
  used.init();
  ok(doc.getElementById('fkCtRoot') === null, 'already-used user sees nothing');
}

console.log('No live slug — Monthly falls back to #plans honestly');
{
  const doc = makeDoc(); const fkClickThrough = load(freshCtx(doc));
  const state = { ct: { seen: false, answers: { volume: 'few', method: 'slide' }, step: 0 } };
  const cfg = JSON.parse(JSON.stringify(BASE));
  cfg.trial.buyUrl = ''; cfg.result = BASE.result;
  const ct = fkClickThrough(Object.assign({}, cfg, { state, save: ()=>{}, isPremium: ()=>false, hasUsed: ()=>false }));
  ct.init(); ct.next(); ct.next();
  const host = doc.getElementById('fkCtRoot');
  ok(host.innerHTML.includes('href="#plans"') && host.innerHTML.includes('See Monthly'), 'no slug -> See Monthly to #plans');
  ok(ct.buildEcho().includes('— mostly, it slides'), 'slide echo reads correctly');
}

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
