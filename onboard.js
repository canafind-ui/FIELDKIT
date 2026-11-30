/* ==========================================================================
   FIELDKIT SHARED — onboarding-before-checkout layer (CanaFind, 2026-11-29:
   "we need to onboard before checkout. Get them excited pre qualified
   before they want to buy. Excited.")

   Research: ~/workspace/research_notes/onboarding-before-checkout-2026-11-29.md
   The pattern (Duolingo / Canva / invoicing apps): value first, aha moment
   = first real output, paywall AT the limit with the user's own numbers,
   trial first / price second. No dark patterns: no countdowns, no fake
   urgency, no guilt copy. Everything is skippable, dismissible, remembered
   in the tool's own localStorage state, and never blocks the tool.
   Premium users never see any of it.

   Three moments:
     1. Welcome strip (first visit): one line what it does + "Try it free"
        that scrolls to the tool. Tool is usable immediately either way.
     2. First-success card (once ever): celebration + what Monthly removes
        for THEM + trial CTA straight to checkout.
     3. Limit prompt (at the free limit): their own usage count + trial
        first, price second + checkout button.

   The buy button still goes straight to Gumroad checkout (?wanted=true) —
   onboarding feeds it, never replaces it. Prices/trials/URLs come from
   pricing.py via shell.onboard_config_js() — never hard-code them here.

   Usage (per tool, after fkUnlock is set up):
     const ob = fkOnboard({
       state: S, save: save, isPremium: isPremium,
       welcome:  { text: '...', target: '#make' },
       success:  { headline: 'First invoice done!', unlocks: 'Monthly removes the 3-invoice limit...' },
       trial:    { days: 14, price: '$14', label: 'Invoice Chaser Monthly', buyUrl: 'https://canafind.gumroad.com/l/kgaalh?wanted=true' },
       usage:    function(){ return { count: activeCount(), limit: 3, noun: 'active invoices' }; }
     });
     ob.init();              // welcome strip on first visit
     ob.success(noteEl);     // at the first-real-action point (noteEl = anchor, optional)
     ob.limitHit(noteEl);    // at the free-limit branch

   State lives in state.ob = { welcomed, celebrated, successes }.
   ========================================================================== */

function fkOnboard(opts){
  const state = opts.state, save = opts.save;
  const isPremium = opts.isPremium || function(){ return false; };
  const welcome = opts.welcome || null;
  const successCfg = opts.success || {};
  const trial = opts.trial || {};
  const usageFn = opts.usage || null;
  if(!state.ob) state.ob = { welcomed:false, celebrated:false, successes:0 };
  const ob = state.ob;

  function trialLine(){
    const days = trial.days || 0;
    const price = trial.price || '';
    return (days ? days + '-day free trial, then ' : '') + price + '/mo';
  }
  function ctaButton(label){
    if(trial.buyUrl){
      return '<a class="btn small" href="' + trial.buyUrl + '">' + label + ' — ' + trialLine() + '</a>';
    }
    return '<a class="btn small" href="#plans">' + label + '</a>';
  }
  function esc(s){
    const d = document.createElement('div');
    d.textContent = s == null ? '' : String(s);
    return d.innerHTML;
  }

  /* ---- 1. Welcome strip (first visit only) ---- */
  function init(){
    if(isPremium() || ob.welcomed || !welcome) return;
    let host = document.getElementById('fkWelcome');
    if(!host){
      host = document.createElement('div');
      host.id = 'fkWelcome';
      const lede = document.querySelector('.lede');
      if(lede) lede.insertAdjacentElement('afterend', host);
      else { const m = document.querySelector('main'); if(m) m.insertBefore(host, m.firstChild); }
    }
    host.innerHTML =
      '<div class="fkwelcome"><div class="fkwelcometext"><strong>New here?</strong> ' + esc(welcome.text) + '</div>' +
      '<div class="fkwelcomebtns"><button class="btn small" id="fkTryFree">Try it free</button>' +
      '<button class="fkx" id="fkWelcomeX" title="Dismiss" aria-label="Dismiss">✕</button></div></div>';
    function done(){ ob.welcomed = true; save(); host.innerHTML = ''; }
    const x = document.getElementById('fkWelcomeX');
    if(x) x.addEventListener('click', done);
    const go = document.getElementById('fkTryFree');
    if(go) go.addEventListener('click', ()=>{
      const target = welcome.target ? document.querySelector(welcome.target) : null;
      done();
      if(target){
        target.scrollIntoView({behavior:'smooth', block:'start'});
        const first = target.querySelector('input, textarea, select, button');
        if(first) setTimeout(()=>{ try { first.focus({preventScroll:true}); } catch(e){} }, 450);
      }
    });
  }

  /* ---- 2. First-success card (once ever) ---- */
  function success(anchorEl){
    ob.successes = (ob.successes || 0) + 1;
    if(isPremium() || ob.celebrated){ save(); return; }
    ob.celebrated = true; save();
    const card = document.createElement('div');
    card.className = 'fkcelebrate';
    card.id = 'fkCelebrateCard';
    card.innerHTML =
      '<button class="fkx" id="fkCelebrateX" title="Dismiss" aria-label="Dismiss">✕</button>' +
      '<div class="fkcelebratehead">🎉 ' + esc(successCfg.headline || 'That worked!') + '</div>' +
      '<p>That\'s the free tier doing its job. ' + esc(successCfg.unlocks || 'Monthly removes the limits.') + '</p>' +
      '<div class="fkcelebratecta">' + ctaButton('Start free trial') +
      '<span class="fkcelebratenote">Cancel anytime — trial end date shown up front, no surprise charge.</span></div>';
    let placed = false;
    if(anchorEl){
      const tool = anchorEl.closest ? anchorEl.closest('.tool') : null;
      if(tool){ tool.insertAdjacentElement('afterend', card); placed = true; }
    }
    if(!placed){
      const host = document.getElementById('fkCelebrate');
      if(host) host.appendChild(card);
      else { const m = document.querySelector('main'); if(m) m.appendChild(card); }
    }
    const x = document.getElementById('fkCelebrateX');
    if(x) x.addEventListener('click', ()=>{ card.remove(); });
    setTimeout(()=>{ card.scrollIntoView({behavior:'smooth', block:'nearest'}); }, 350);
  }

  /* ---- 3. Limit prompt (at the free limit) ---- */
  function limitHit(el){
    if(!el) return;
    const u = usageFn ? usageFn() : null;
    let usageLine = '';
    if(u && u.limit){
      usageLine = 'You\'ve got <strong>' + u.count + ' ' + esc(u.noun) + '</strong> — that\'s the free limit. ';
    } else if(u && u.count){
      usageLine = 'You\'ve used this <strong>' + u.count + ' time' + (u.count === 1 ? '' : 's') + '</strong> on this device. ';
    }
    el.innerHTML =
      '<span class="fklimit">' + usageLine +
      '<strong>' + esc(trial.label || 'Monthly') + '</strong> ' + esc(opts.limitLine || 'removes the limit') + ': ' +
      (trial.days ? '<strong>' + trial.days + '-day free trial</strong>, then ' : '') + esc(trial.price || '') + '/mo. ' +
      (trial.buyUrl
        ? '<a class="btn small" href="' + trial.buyUrl + '">Start free trial</a>'
        : '<a href="#plans">See Monthly</a>') +
      '</span>';
  }

  return { init, success, limitHit };
}
