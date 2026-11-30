/* Node test — FieldKit onboarding-before-checkout layer (onboard.js).
   Run: node test-onboard.js
   Verifies: welcome strip shows on first visit only and is remembered;
   first-success card shows once ever; premium users see nothing;
   limit prompt shows the user's own usage, trial first, price second;
   buy CTA goes straight to checkout when a slug is live, else #plans. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const src = fs.readFileSync(path.join(__dirname, 'onboard.js'), 'utf8');

/* Minimal DOM stub: elements are plain objects with the bits onboard.js uses. */
function makeEl(tag){
  const el = {
    tagName: (tag || 'div').toUpperCase(), children: [], _html: '', id: '', className: '',
    listeners: {}, removed: false, scrolled: false,
    set innerHTML(v){ this._html = v; },
    get innerHTML(){ return this._html; },
    appendChild(c){ this.children.push(c); return c; },
    insertAdjacentElement(pos, c){ this.children.push(c); return c; },
    addEventListener(ev, fn){ this.listeners[ev] = fn; },
    remove(){ this.removed = true; },
    scrollIntoView(){ this.scrolled = true; },
    closest(){ return null; },
    querySelector(){ return null; },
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
      return null;
    },
    register(id, el){ el.id = id; byId[id] = el; return el; },
  };
  /* createElement('div') for esc(): needs textContent -> innerHTML behaviour */
  const origCreate = doc.createElement;
  doc.createElement = (tag)=>{
    const el = origCreate(tag);
    let tc = '';
    Object.defineProperty(el, 'textContent', {
      get(){ return tc; },
      set(v){ tc = String(v); el._html = tc.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    });
    return el;
  };
  return doc;
}

function freshCtx(doc){
  return vm.createContext({ document: doc, console, setTimeout: (fn)=>0 });
}
function load(ctx){
  vm.runInContext(src + '\n;globalThis.__fk = { fkOnboard };', ctx);
  return ctx.__fk.fkOnboard;
}

let pass = 0, fail = 0;
function ok(cond, label){
  if(cond){ pass++; console.log('  ok  ' + label); }
  else { fail++; console.log('  FAIL ' + label); }
}

const BASE = {
  welcome: { text: 'Make an invoice in a minute.', target: '#make' },
  success: { headline: 'First invoice done!', unlocks: 'Monthly removes the 3-invoice limit.' },
  trial: { days: 14, price: '$14', label: 'Invoice Chaser Monthly', buyUrl: 'https://canafind.gumroad.com/l/kgaalh?wanted=true' },
  usage: function(){ return { count: 3, limit: 3, noun: 'active invoices' }; }
};

console.log('Welcome strip — first visit only, remembered');
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {}; let saves = 0;
  const host = doc.register('fkWelcome', makeEl('div'));
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>saves++, isPremium: ()=>false }));
  ob.init();
  ok(host.innerHTML.includes('Try it free') && host.innerHTML.includes('Make an invoice'), 'welcome strip renders with Try it free');
  ok(state.ob && state.ob.welcomed === false, 'not marked welcomed until acted on');
  /* simulate dismiss via the X button: onboard.js looks it up by id after render;
     our stub returns null for unregistered ids, so register the buttons first */
}
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = { ob: { welcomed: true, celebrated: false, successes: 0 } };
  const host = doc.register('fkWelcome', makeEl('div'));
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false }));
  ob.init();
  ok(host.innerHTML === '', 'returning visitor sees no welcome strip');
}
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const host = doc.register('fkWelcome', makeEl('div'));
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>true }));
  ob.init();
  ok(host.innerHTML === '', 'premium user sees no welcome strip');
}

console.log('First-success card — once ever, straight to checkout');
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {}; let saves = 0;
  const host = doc.register('fkCelebrate', makeEl('div'));
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>saves++, isPremium: ()=>false }));
  ob.success(null);
  ok(host.children.length === 1, 'celebration card rendered');
  const html = host.children[0].innerHTML;
  ok(html.includes('First invoice done!'), 'headline shown');
  ok(html.includes("That's the free tier doing its job"), 'free-tier line shown');
  ok(html.includes('Monthly removes the 3-invoice limit'), 'what Monthly unlocks shown');
  ok(html.includes('https://canafind.gumroad.com/l/kgaalh?wanted=true'), 'CTA goes straight to checkout (wanted=true)');
  ok(html.includes('14-day free trial, then $14/mo'), 'trial first, price second');
  ok(state.ob.celebrated === true && state.ob.successes === 1, 'celebrated + success counted in state');
  ob.success(null);
  ok(host.children.length === 1 && state.ob.successes === 2, 'second success: no new card, count still increments');
}
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const host = doc.register('fkCelebrate', makeEl('div'));
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>true }));
  ob.success(null);
  ok(host.children.length === 0, 'premium user sees no celebration card');
}
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const host = doc.register('fkCelebrate', makeEl('div'));
  const cfg = JSON.parse(JSON.stringify(BASE)); cfg.trial.buyUrl = '';
  cfg.usage = BASE.usage;
  const ob = fkOnboard(Object.assign({}, cfg, { state, save: ()=>{}, isPremium: ()=>false }));
  ob.success(null);
  ok(host.children[0].innerHTML.includes('href="#plans"'), 'no live slug -> CTA falls back to #plans');
}

console.log('Limit prompt — own usage, trial first');
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const ob = fkOnboard(Object.assign({}, BASE, { state, save: ()=>{}, isPremium: ()=>false }));
  const note = makeEl('p');
  ob.limitHit(note);
  ok(note.innerHTML.includes('3 active invoices'), 'shows their own count');
  ok(note.innerHTML.includes("that's the free limit"), 'names the free limit');
  const trialAt = note.innerHTML.indexOf('14-day free trial');
  const priceAt = note.innerHTML.indexOf('$14/mo');
  ok(trialAt >= 0 && priceAt > trialAt, 'trial comes before price');
  ok(note.innerHTML.includes('wanted=true'), 'checkout button straight to checkout');
}
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const cfg = JSON.parse(JSON.stringify(BASE)); cfg.trial.buyUrl = ''; cfg.usage = BASE.usage;
  const ob = fkOnboard(Object.assign({}, cfg, { state, save: ()=>{}, isPremium: ()=>false }));
  const note = makeEl('p');
  ob.limitHit(note);
  ok(note.innerHTML.includes('See Monthly') && note.innerHTML.includes('#plans'), 'no live slug -> See Monthly to #plans');
}

console.log('Count-only usage (calculators)');
{
  const doc = makeDoc(); const fkOnboard = load(freshCtx(doc));
  const state = {};
  const cfg = Object.assign({}, BASE, { usage: function(){ return { count: 5 }; } });
  const ob = fkOnboard(Object.assign({}, cfg, { state, save: ()=>{}, isPremium: ()=>false }));
  const note = makeEl('p');
  ob.limitHit(note);
  ok(note.innerHTML.includes('5 times'), 'count-only usage renders');
}

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
