/* Node test — FieldKit deal banner (dealbanner.js).
   Run: node test-dealbanner.js
   Verifies: banner shows only on tracked arrivals (?from=<platform>);
   opener matches the platform; bundle price/trial from config; CTA goes
   straight to checkout when a slug is live, else #plans; dismissal is
   remembered; premium users see nothing; direct arrivals see nothing;
   the from param is stripped from the URL. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const src = fs.readFileSync(path.join(__dirname, 'dealbanner.js'), 'utf8');

function makeEl(tag) {
  const el = {
    tagName: (tag || 'div').toUpperCase(), children: [], _html: '', id: '', className: '',
    listeners: {}, removed: false,
    set innerHTML(v) { this._html = v; },
    get innerHTML() { return this._html; },
    appendChild(c) { this.children.push(c); return c; },
    insertAdjacentElement(pos, c) { this.children.push(c); return c; },
    addEventListener(ev, fn) { this.listeners[ev] = fn; },
    remove() { this.removed = true; },
    querySelector() { return null; },
  };
  return el;
}
function makeDoc() {
  const byId = {};
  const doc = {
    _byId: byId,
    getElementById(id) { return byId[id] || null; },
    querySelector(sel) {
      if (sel === '.lede') { if (!byId.lede) byId.lede = makeEl('p'); return byId.lede; }
      if (sel === 'main') { if (!byId.main) byId.main = makeEl('main'); return byId.main; }
      return null;
    },
    register(id, el) { el.id = id; byId[id] = el; return el; },
  };
  doc.createElement = (tag) => {
    const el = makeEl(tag);
    let tc = '';
    Object.defineProperty(el, 'textContent', {
      get() { return tc; },
      set(v) { tc = String(v); el._html = tc.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
    });
    /* Banner code looks up its dismiss button by id right after setting
       innerHTML; auto-register it when the html carries the id. */
    const origSet = Object.getOwnPropertyDescriptor(el, 'innerHTML');
    Object.defineProperty(el, 'innerHTML', {
      get() { return el._html; },
      set(v) {
        el._html = v;
        if (typeof v === 'string' && v.includes('id="fkDealX"') && !byId.fkDealX) {
          byId.fkDealX = makeEl('button');
        }
      }
    });
    return el;
  };
  return doc;
}
function makeWindow(search) {
  const replaced = [];
  return {
    _replaced: replaced,
    location: { search: search || '', href: 'https://invoice-chaser.canafind.workers.dev/' + (search || '') },
    history: { replaceState(a, b, u) { replaced.push(u); } },
  };
}
function freshCtx(doc, win) {
  return vm.createContext({ document: doc, window: win, URL, URLSearchParams, console });
}
function load(ctx) {
  vm.runInContext(src + '\n;globalThis.__fk = { fkDealBanner };', ctx);
  return ctx.__fk;
}

let passed = 0, failed = 0;
function check(name, fn) {
  try { fn(); passed++; }
  catch (e) { failed++; console.log('FAIL: ' + name + ' — ' + e.message); }
}
function assert(cond, msg) { if (!cond) throw new Error(msg || 'assertion failed'); }

const DEAL = { groupName: 'Trades & Money', price: '$24.99', days: 14,
               buyUrl: 'https://canafind.gumroad.com/l/wrpryv?wanted=true' };

function runBanner(search, opts) {
  opts = opts || {};
  const doc = makeDoc();
  const win = makeWindow(search);
  const state = opts.state || {};
  let saves = 0;
  const fk = load(freshCtx(doc, win));
  fk.fkDealBanner({
    state, save: () => { saves++; }, isPremium: () => !!opts.premium,
    deal: opts.deal || DEAL,
  });
  return { doc, win, state, saves: () => saves };
}
function bannerHtml(r) {
  const lede = r.doc._byId.lede;
  if (!lede || !lede.children.length) return '';
  return lede.children.map(c => c.innerHTML).join('');
}

check('tracked arrival shows banner with platform opener + bundle deal', () => {
  const r = runBanner('?from=fb-reel');
  const html = bannerHtml(r);
  assert(html.includes('Came from our video?'), 'opener missing: ' + html);
  assert(html.includes('Trades &amp; Money') || html.includes('Trades & Money'), 'group name missing');
  assert(html.includes('$24.99/mo'), 'price missing');
  assert(html.includes('14-day free trial'), 'trial missing');
  assert(html.includes('https://canafind.gumroad.com/l/wrpryv?wanted=true'), 'checkout CTA missing');
  assert(r.state.deal.seenFrom === 'fb-reel', 'seenFrom not recorded');
});
check('aliases normalize (pin -> pinterest opener)', () => {
  const r = runBanner('?from=pin');
  assert(bannerHtml(r).includes('Came from our pin?'), 'pin opener missing');
  assert(r.state.deal.seenFrom === 'pinterest');
});
check('qr opener', () => {
  const r = runBanner('?from=qr');
  assert(bannerHtml(r).includes('Scanned our code?'), 'qr opener missing');
});
check('direct arrival shows nothing', () => {
  const r = runBanner('');
  assert(bannerHtml(r) === '', 'banner shown on direct arrival');
});
check('unknown from shows nothing', () => {
  const r = runBanner('?from=tiktok');
  assert(bannerHtml(r) === '', 'banner shown for unknown platform');
});
check('premium users see nothing', () => {
  const r = runBanner('?from=fb-reel', { premium: true });
  assert(bannerHtml(r) === '', 'banner shown to premium user');
});
check('dismissal is remembered', () => {
  const r = runBanner('?from=youtube');
  const x = r.doc._byId.fkDealX;
  assert(x && x.listeners.click, 'dismiss button not wired');
  x.listeners.click();
  assert(r.state.deal.dismissed === true, 'dismissed not saved');
  const r2 = runBanner('?from=youtube', { state: r.state });
  assert(bannerHtml(r2) === '', 'banner re-shown after dismissal');
});
check('no live slug -> CTA falls back to #plans', () => {
  const r = runBanner('?from=facebook', { deal: { groupName: 'Life', price: '$7.99', days: 7, buyUrl: '' } });
  const html = bannerHtml(r);
  assert(html.includes('href="#plans"'), 'plans fallback missing: ' + html);
  assert(!html.includes('gumroad.com'), 'unexpected gumroad link');
});
check('from param stripped from URL', () => {
  const r = runBanner('?from=fb-reel&x=1');
  assert(r.win._replaced.length === 1, 'replaceState not called');
  const u = new URL(r.win._replaced[0]);
  assert(!u.searchParams.has('from'), 'from not stripped');
  assert(u.searchParams.get('x') === '1', 'other params must survive');
});
check('no deal configured -> nothing (honest silence)', () => {
  const r = runBanner('?from=fb-reel', { deal: {} });
  assert(bannerHtml(r) === '', 'banner shown without a deal');
});

console.log('\n' + passed + ' passed, ' + failed + ' failed');
process.exit(failed ? 1 : 0);
