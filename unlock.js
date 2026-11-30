/* ==========================================================================
   FIELDKIT SHARED — code-unlock module (browser JS) — v2 GROUP-SCOPED
   (CanaFind, 2026-11-29 02:03: all-access yearly retired; monthly-first,
   per-group bundles + per-tool monthlies; yearly = 12 x monthly.)

   Code algorithm (unchanged): code = 'TINL-' + SHA256(lowercase(email)
   + SALT).hex[0..8], grouped 4-4. What changed: the SALT scopes the code.

     legacy salt     ('tinl-focus-premium-2026')  -> unlocks EVERYTHING,
                       permanent (grandfathered pre-Nov-29-2026 buyers)
     everything salt ('canafind-everything-2026') -> unlocks everything
     group salt      ('canafind-<group>-2026')    -> that group's tools
     tool salt       ('canafind-tool-<slug>-2026')-> that one tool

   A tool accepts: legacy + everything + its group + its own tool code.
   Scoped (non-legacy) activations run on the windowDays clock (35 for
   monthly memberships — re-enter the same code to renew). Legacy codes
   always activate permanently, whatever windowDays says.

   Generator: ~/workspace/focus-timer/make_code.py (scope argument) ·
   Instant unlock page: https://canafind-shop.canafind.workers.dev/premium/
   Pricing source of truth: ~/workspace/fieldkit/shared/pricing.py
   (salts mirrored there — KEEP IN SYNC).

   Known accepted weakness: salts are visible in page JS, so codes are
   forgeable by a technical person — accepted at this price scale
   (documented in the 2026-11-28 security audit). Worst case is free
   access, never data.

   Usage:
     const unlock = fkUnlock({ state: S, save: ()=>fkSaveState(LS_KEY, S),
                               group: 'pdf', tool: 'pdf-tools',
                               windowDays: 35, onChange: applyPremiumUI });
     unlock.isPremium()  -> bool
     unlock.activate()   -> reads #unlockEmail/#unlockCode, writes #checkoutNote
   group/tool omitted -> legacy-only (pre-v2 behaviour).
   ========================================================================== */

const FK_LEGACY_SALT = 'tinl-focus-premium-2026';
const FK_CODE_SALT = FK_LEGACY_SALT; /* pre-v2 alias, kept for compat */
const FK_EVERYTHING_SALT = 'canafind-everything-2026';
const FK_GROUP_SALTS = {
  pdf: 'canafind-pdf-2026',
  trades: 'canafind-trades-2026',
  games: 'canafind-games-2026',
  life: 'canafind-life-2026',
  creator: 'canafind-creator-2026'
};

function fkToolSalt(tool){ return 'canafind-tool-' + tool + '-2026'; }

/* Salts a tool accepts, in check order. */
function fkAcceptedSalts(group, tool){
  const salts = [FK_LEGACY_SALT, FK_EVERYTHING_SALT];
  if(group && FK_GROUP_SALTS[group]) salts.push(FK_GROUP_SALTS[group]);
  if(tool) salts.push(fkToolSalt(tool));
  return salts;
}

async function fkExpectedCode(email, salt){
  const data = new TextEncoder().encode(email.trim().toLowerCase() + (salt || FK_LEGACY_SALT));
  const buf = await crypto.subtle.digest('SHA-256', data);
  const hex = [...new Uint8Array(buf)].map(b=>b.toString(16).padStart(2,'0')).join('').toUpperCase();
  return 'TINL-' + hex.slice(0,4) + '-' + hex.slice(4,8);
}

/* Returns the salt the code matched, or null. */
async function fkMatchedSalt(email, code, group, tool){
  for(const salt of fkAcceptedSalts(group, tool)){
    if(code === await fkExpectedCode(email, salt)) return salt;
  }
  return null;
}

function fkUnlock(opts){
  const state = opts.state, save = opts.save, windowDays = opts.windowDays || 0;
  const group = opts.group || null, tool = opts.tool || null;
  const onChange = opts.onChange || function(){};
  const okMsg = opts.okMsg || 'Unlocked. Welcome in.';
  const badMsg = opts.badMsg || 'That code does not match that email. Check both and try again.';
  function isPremium(){
    return !!state.premium && (!state.premiumUntil || state.premiumUntil > Date.now());
  }
  async function activate(){
    const emailEl = document.getElementById('unlockEmail');
    const codeEl = document.getElementById('unlockCode');
    const note = document.getElementById('checkoutNote');
    const email = emailEl ? emailEl.value.trim() : '';
    const code = codeEl ? codeEl.value.trim().toUpperCase() : '';
    if(!email || !code){ if(note) note.textContent = 'Enter your email and your unlock code.'; return false; }
    const salt = await fkMatchedSalt(email, code, group, tool);
    if(salt){
      state.premium = true;
      /* Legacy codes are grandfathered permanent; scoped codes run on
         the membership window (0 = permanent where a product sets it). */
      state.premiumUntil = (salt === FK_LEGACY_SALT || !windowDays)
        ? 0 : Date.now() + windowDays*24*3600*1000;
      state.email = email;
      save(); onChange();
      if(note) note.textContent = okMsg;
      return true;
    }
    if(note) note.textContent = badMsg;
    return false;
  }
  /* Generic badge/banner/note wiring. Products with extra UI keep their own
     applyPremiumUI and call this for the common parts. */
  function applyCommonUI(badgeText){
    const badge = document.getElementById('premiumBadge');
    if(badge) badge.classList.toggle('hidden', !isPremium());
    const banner = document.getElementById('freeBanner');
    if(banner) banner.classList.toggle('hidden', isPremium() || state.bannerHidden === todayKey());
    const note = document.getElementById('checkoutNote');
    if(note && !note.textContent){
      if(isPremium()) note.textContent = (badgeText || 'Premium') + ' is active on this device' + (state.email ? ' (' + state.email + ')' : '') + '.';
      else if(state.premium) note.textContent = (badgeText || 'Premium') + ' paused — re-enter your code to reactivate.';
    }
  }
  return { isPremium, activate, applyCommonUI };
}
