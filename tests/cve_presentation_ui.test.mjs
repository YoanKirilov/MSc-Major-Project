import assert from 'node:assert/strict';
import test from 'node:test';
import { cvePresentation, referenceRelevance } from '../app/static/js/cve-presentation.mjs';

test('old empty saved lookups get current actions without missing-link instructions or AI attribution', () => {
  const record = { status: 'no_matches', results: [], ai_source: 'ollama',
    ai_prompt_version: 'cve-context-1', explanation: ['Use the CVE link to read the details.'] };
  const before = structuredClone(record);
  const view = cvePresentation(record);
  assert.match(view.meaning, /does not establish.*safe/);
  assert.match(view.next_steps.join(' '), /model.*manufacturer.*device updates/);
  assert.doesNotMatch(JSON.stringify(view), /Use the CVE link|reference numbers below/);
  assert.equal(view.modelSelected, false);
  assert.deepEqual(record, before);
});

test('unknown or incomplete coverage is not presented as an empty successful check', () => {
  const view = cvePresentation({ status: 'no_matches', related_status: 'coverage_unknown' });
  assert.match(view.headline, /could not finish/);
  assert.match(view.meaning, /cannot tell/);
  assert.match(view.notice, /missing results do not mean/);
  const partial = cvePresentation({ status: 'no_matches', related_search_incomplete: true });
  assert.match(partial.notice, /could not be assessed/);
});

test('same-product background is distinguished from version evidence without creating a safety verdict', () => {
  const background = referenceRelevance({ version_assessment: { status: 'different_versions' } });
  assert.match(background.label, /Background: different versions/);
  assert.match(background.meaning, /does not verify/);
  const possible = referenceRelevance({ version_assessment: { status: 'possible_match' } });
  assert.match(possible.meaning, /still need checking/);
  assert.match(referenceRelevance({}).label, /unknown/);
  assert.match(referenceRelevance({}, true).meaning, /could not be checked reliably/);
  const view = cvePresentation({ status: 'no_matches', related_results: [
    { version_assessment: { status: 'different_versions' } },
  ] });
  assert.match(view.headline, /different versions/);
  assert.match(view.meaning, /does not verify.*or show.*safe/);
});

test('new model-selected actions are attributed only with the current guidance version', () => {
  const guidance = { meaning: 'Reviewed meaning', limitation: 'Reviewed limitation',
    next_steps: ['Reviewed action'], help: 'Reviewed help' };
  const record = { status: 'no_matches', ai_source: 'ollama',
    ai_prompt_version: 'cve-context-2', guidance };
  assert.equal(cvePresentation(record).modelSelected, true);
  assert.equal(cvePresentation(record).next_steps[0], 'Reviewed action');
  assert.equal(cvePresentation({ ...record, ai_prompt_version: 'cve-context-1' }).modelSelected, false);
});
