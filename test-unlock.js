/* Node test — FieldKit group-scoped unlock logic (unlock.js v2).
   Run: node test-unlock.js
   Verifies: group code unlocks group tool, rejects other group; tool code
   unlocks only its tool; everything code unlocks all; legacy code unlocks
   all; wrong email rejects. */
const fs = require('fs');
const path = require('path');

const vm = require('vm');
const src = fs.readFileSync(path.join(__dirname, 'unlock.js'), 'utf8');
/* unlock.js references `document` only inside activate()/applyCommonUI(),
   which we don't call here. Run it in a fresh context with web crypto. */
const ctx = vm.createContext({ crypto: globalThis.crypto, TextEncoder, console });
vm.runInContext(src + '\n;globalThis.__fk = { FK_LEGACY_SALT, FK_EVERYTHING_SALT, FK_GROUP_SALTS, fkToolSalt, fkAcceptedSalts, fkExpectedCode, fkMatchedSalt };', ctx);
const { FK_LEGACY_SALT, FK_EVERYTHING_SALT, FK_GROUP_SALTS, fkToolSalt, fkAcceptedSalts, fkExpectedCode, fkMatchedSalt } = ctx.__fk;

let pass = 0, fail = 0;
function ok(cond, label){
  if(cond){ pass++; console.log('  ok  ' + label); }
  else { fail++; console.log('  FAIL ' + label); }
}

(async () => {
  const email = 'Buyer@Example.com';
  const legacyCode = await fkExpectedCode(email, FK_LEGACY_SALT);
  const everythingCode = await fkExpectedCode(email, FK_EVERYTHING_SALT);
  const pdfCode = await fkExpectedCode(email, FK_GROUP_SALTS.pdf);
  const tradesCode = await fkExpectedCode(email, FK_GROUP_SALTS.trades);
  const toolboxCode = await fkExpectedCode(email, fkToolSalt('pdf-tools'));
  const invoiceCode = await fkExpectedCode(email, fkToolSalt('invoice-chaser'));

  console.log('Code format + determinism');
  ok(/^TINL-[0-9A-F]{4}-[0-9A-F]{4}$/.test(legacyCode), 'legacy code format TINL-XXXX-XXXX: ' + legacyCode);
  ok(legacyCode === await fkExpectedCode('buyer@example.com', FK_LEGACY_SALT), 'email case-insensitive');
  ok(legacyCode !== pdfCode && pdfCode !== everythingCode, 'different salts -> different codes');

  console.log('Group scoping — PDF tool (pdf-tools)');
  ok(await fkMatchedSalt(email, pdfCode, 'pdf', 'pdf-tools') === FK_GROUP_SALTS.pdf, 'PDF group code unlocks PDF tool');
  ok(await fkMatchedSalt(email, tradesCode, 'pdf', 'pdf-tools') === null, 'Trades group code REJECTED on PDF tool');
  ok(await fkMatchedSalt(email, toolboxCode, 'pdf', 'pdf-tools') === fkToolSalt('pdf-tools'), 'tool code unlocks its own tool');
  ok(await fkMatchedSalt(email, invoiceCode, 'pdf', 'pdf-tools') === null, 'other tool code REJECTED on PDF tool');

  console.log('Group scoping — Trades tool (invoice-chaser)');
  ok(await fkMatchedSalt(email, tradesCode, 'trades', 'invoice-chaser') === FK_GROUP_SALTS.trades, 'Trades group code unlocks Trades tool');
  ok(await fkMatchedSalt(email, pdfCode, 'trades', 'invoice-chaser') === null, 'PDF group code REJECTED on Trades tool');
  ok(await fkMatchedSalt(email, invoiceCode, 'trades', 'invoice-chaser') === fkToolSalt('invoice-chaser'), 'invoice tool code unlocks invoice-chaser');

  console.log('Everything + legacy unlock all');
  ok(await fkMatchedSalt(email, everythingCode, 'pdf', 'pdf-tools') === FK_EVERYTHING_SALT, 'Everything code unlocks PDF tool');
  ok(await fkMatchedSalt(email, everythingCode, 'trades', 'invoice-chaser') === FK_EVERYTHING_SALT, 'Everything code unlocks Trades tool');
  ok(await fkMatchedSalt(email, legacyCode, 'pdf', 'pdf-tools') === FK_LEGACY_SALT, 'legacy code unlocks PDF tool');
  ok(await fkMatchedSalt(email, legacyCode, 'creator', 'transcribe') === FK_LEGACY_SALT, 'legacy code unlocks Creator tool');
  ok(await fkMatchedSalt(email, legacyCode, null, null) === FK_LEGACY_SALT, 'legacy code works with no group/tool (pre-v2 pages)');

  console.log('Rejections');
  ok(await fkMatchedSalt('other@example.com', pdfCode, 'pdf', 'pdf-tools') === null, 'wrong email rejected');
  ok(await fkMatchedSalt(email, 'TINL-0000-0000', 'pdf', 'pdf-tools') === null, 'junk code rejected');
  ok(await fkMatchedSalt(email, pdfCode, null, null) === null, 'group code rejected on legacy-only config');

  console.log('Accepted-salt lists');
  const s = fkAcceptedSalts('pdf', 'pdf-tools');
  ok(s.length === 4 && s[0] === FK_LEGACY_SALT && s[1] === FK_EVERYTHING_SALT && s[2] === FK_GROUP_SALTS.pdf && s[3] === 'canafind-tool-pdf-tools-2026', 'pdf-tools accepts [legacy, everything, pdf, tool]');

  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
