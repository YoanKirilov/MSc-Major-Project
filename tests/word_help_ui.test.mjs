import test from 'node:test';
import assert from 'node:assert/strict';
import { WORD_DEFINITIONS, explainableWords } from '../app/static/js/word-definitions.mjs';

test('word help retains case and text offsets, including longest phrases', () => {
  const input = 'IP address: IPv4, TCP port 443, HTTPS and software fingerprints; CVEs need review.';
  const matches = explainableWords(input);
  assert.deepEqual(matches.map(item => item.term.key), ['ip', 'ipv4', 'tcp', 'port', 'https', 'fingerprint', 'cve']);
  for (const match of matches) assert.equal(input.slice(match.index, match.index + match.text.length), match.text);
});

test('technical help never splits identifiers, URLs, file names or ordinary words', () => {
  assert.deepEqual(explainableWords('CVE-2026-12345 http-server my_hostname.json service_id exported transport ipconfig'), []);
  assert.deepEqual(explainableWords(null), []);
});

test('open filtered result is one qualified explanation, not an open-service claim', () => {
  const matches = explainableWords('open|filtered and open ports');
  assert.deepEqual(matches.map(item => item.term.key), ['filtered', 'port']);
  assert.match(matches[0].term.description, /does not confirm an open service/);
});

test('definitions have stable unique identifiers, short reviewed descriptions and no markup', () => {
  assert.equal(new Set(WORD_DEFINITIONS.map(item => item.key)).size, WORD_DEFINITIONS.length);
  for (const term of WORD_DEFINITIONS) {
    assert.match(term.key, /^[a-z][a-z0-9-]+$/);
    assert.ok(term.description.split(/\s+/).length <= 60, term.key);
    assert.doesNotMatch(term.description, /[<>]/);
    for (const alias of term.aliases) assert.equal(explainableWords(alias)[0]?.term.key, term.key, alias);
  }
});

test('definitions preserve the important evidence limitations', () => {
  const terms = new Map(WORD_DEFINITIONS.map(item => [item.key, item.description]));
  assert.match(terms.get('ip'), /alone does not prove/);
  assert.match(terms.get('cve'), /not confirmation/);
  assert.match(terms.get('mdns'), /unverified claims/);
  assert.match(terms.get('confidence'), /not a safety score/);
  assert.match(terms.get('timeout'), /incomplete/);
  assert.match(terms.get('nvd'), /sends software details/);
});
