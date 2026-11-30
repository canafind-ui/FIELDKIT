/* ==========================================================================
   FIELDKIT SHARED — deal banner ("click back notice", CanaFind, 2026-11-29:
   "if needed a click back notice for a better deal if they sign up for
   whatever we sell").

   When a visitor arrives on a tool page through a tracked link
   (go.canafind.workers.dev/<slug>?from=<platform> — see
   ~/workspace/fieldkit/CLICK-COUNTER.md), the redirect passes the
   normalized platform through as ?from=. This module reads it and shows
   ONE small dismissible banner: "Came from our video? Here's the better
   deal: the whole <group> group — $<price>/mo, <days>-day free trial."
   The better deal is the group bundle (vs the single tool). Prices,
   trials and buy URLs come from pricing.py via
   pricing.deal_config_js() — never hard-code them here.

   Rules (same as onboard.js): skippable, dismissible, remembered in the
   tool's own localStorage state, never blocks the tool, no dark patterns
   (no countdowns, no fake urgency). Premium users never see it. The
   `from` param is stripped from the URL after reading so refreshes and
   shares don't carry it.

   Usage (per tool, after fkOnboard is set up):
     fkDealBanner({
       state: S, save: save, isPremium: isPremium,
       deal: { groupName: 'Trades & Money', price: '$24.99', days: 14,
               buyUrl: 'https://canafind.gumroad.com/l/wrpryv?wanted=true' }
     });

   State lives in state.deal = { dismissed, seenFrom }.
   ========================================================================== */

function fkDealBanner(opts){
  const state = opts.state, save = opts.save;
  const isPremium = opts.isPremium || function(){ return false; };
  const deal = opts.deal || {};
  if(!state.deal) state.deal = { dismissed:false, seenFrom:'' };
  const db = state.deal;

  /* Platform normalization — mirrors go-counter/core.js (the counter
     already normalizes before pass-through; this covers direct links
     that carry an alias like ?from=reel). */
  const ALIASES = {
    'fb-reel':'fb-reel', 'facebook-reel':'fb-reel', 'reel':'fb-reel', 'reels':'fb-reel',
    'fb':'facebook', 'facebook':'facebook', 'fb-post':'facebook',
    'pin':'pinterest', 'pinterest':'pinterest',
    'yt':'youtube', 'youtube':'youtube', 'shorts':'youtube', 'yt-shorts':'youtube',
    'ig':'instagram', 'instagram':'instagram',
    'x':'x', 'twitter':'x',
    'gumroad':'gumroad', 'email':'email', 'qr':'qr', 'qr-code':'qr'
  };
  const OPENERS = {
    'fb-reel':'Came from our video?',
    'youtube':'Came from our video?',
    'pinterest':'Came from our pin?',
    'facebook':'Came from our post?',
    'instagram':'Came from our post?',
    'x':'Came from our post?',
    'qr':'Scanned our code?',
    'email':'Came from our email?',
    'gumroad':'Came from our store page?'
  };

  function readFrom(){
    if(opts.from != null) return String(opts.from);
    try {
      const q = new URLSearchParams(window.location.search);
      return q.get('from') || '';
    } catch(e){ return ''; }
  }
  function cleanUrl(){
    try {
      const u = new URL(window.location.href);
      if(u.searchParams.has('from')){
        u.searchParams.delete('from');
        window.history.replaceState(null, '', u.toString());
      }
    } catch(e){ /* file:// or old browser — dismissal memory covers it */ }
  }
  function esc(s){
    const d = document.createElement('div');
    d.textContent = s == null ? '' : String(s);
    return d.innerHTML;
  }
  function trialLine(){
    const days = deal.days || 0;
    return (days ? days + '-day free trial, then ' : '') + (deal.price || '') + '/mo';
  }

  function init(){
    const raw = readFrom();
    const platform = ALIASES[String(raw).trim().toLowerCase()] || '';
    cleanUrl();
    if(!platform) return;                    /* direct arrival — no banner */
    if(isPremium() || db.dismissed) return;  /* already in, or said no */
    if(!deal.groupName || !deal.price) return; /* nothing honest to offer */
    db.seenFrom = platform; save();

    let host = document.getElementById('fkDeal');
    if(!host){
      host = document.createElement('div');
      host.id = 'fkDeal';
      const lede = document.querySelector('.lede');
      if(lede) lede.insertAdjacentElement('afterend', host);
      else { const m = document.querySelector('main'); if(m) m.insertBefore(host, m.firstChild); }
    }
    const cta = deal.buyUrl
      ? '<a class="btn small" href="' + deal.buyUrl + '">Start free trial — ' + trialLine() + '</a>'
      : '<a class="btn small" href="#plans">See the deal — ' + trialLine() + '</a>';
    host.innerHTML =
      '<div class="fkdeal"><div class="fkdealtext"><strong>' + esc(OPENERS[platform] || 'Came from one of our links?') +
      '</strong> Here\'s the better deal: the whole <strong>' + esc(deal.groupName) + '</strong> group — ' +
      esc(trialLine()) + '. Cancel anytime.</div>' +
      '<div class="fkdealbtns">' + cta +
      '<button class="fkx" id="fkDealX" title="Dismiss" aria-label="Dismiss">✕</button></div></div>';
    const x = document.getElementById('fkDealX');
    if(x) x.addEventListener('click', ()=>{ db.dismissed = true; save(); host.innerHTML = ''; });
  }

  init();
  return { init };
}
