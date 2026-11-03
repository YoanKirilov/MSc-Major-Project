import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

// Run the real page controller with isolated requests and native-select semantics.
// The browser regressions separately exercise actual keyboard, layout and focus.
const source = fs.readFileSync(process.env.NETGUARD_SETTINGS_SOURCE
  || new URL('../app/static/js/settings.js', import.meta.url), 'utf8').replace(/^import .*\r?\n/gm, '');
const settle = () => new Promise(resolve => setImmediate(resolve));
const deferred = () => {
  let resolve, reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return { promise, resolve, reject };
};

class Element {
  constructor(document, id = '', tag = 'div') {
    this.document = document; this.id = id; this.tagName = tag.toUpperCase();
    this.listeners = new Map(); this.attributes = new Map(); this.children = [];
    this.textContent = ''; this.disabled = false; this.hidden = false; this.checked = false;
    this.selected = false; this._value = ''; this.labels = [{ textContent: id }];
  }
  get value() {
    return this.tagName === 'SELECT'
      ? (this.children.find(child => child.selected) || this.children[0])?.value || '' : this._value;
  }
  set value(value) {
    this._value = value;
    if (this.tagName === 'SELECT') this.children.forEach(child => { child.selected = child.value === value; });
  }
  append(...nodes) {
    for (const node of nodes) {
      if (this.tagName === 'SELECT' && node.selected) this.children.forEach(child => { child.selected = false; });
      this.children.push(node);
    }
  }
  replaceChildren(...nodes) { this.children = []; this.append(...nodes); }
  addEventListener(type, listener) {
    if (!this.listeners.has(type)) this.listeners.set(type, []);
    this.listeners.get(type).push(listener);
  }
  async fire(type) {
    const event = { target: this, currentTarget: this, preventDefault() {} };
    for (const listener of this.listeners.get(type) || []) await listener(event);
    if (['change', 'input'].includes(type) && this.id !== 'settings-form') {
      for (const listener of this.document.get('settings-form').listeners.get(type) || []) await listener(event);
    }
  }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  removeAttribute(name) { this.attributes.delete(name); }
  getAttribute(name) { return this.attributes.get(name) ?? null; }
  focus() { this.document.activeElement = this; }
  closest() { return this.document.get('advanced'); }
  querySelector(selector) { return selector === 'h2' ? this.document.get('error-title') : null; }
}

function fixture({ choices = [], hold = null } = {}) {
  const nodes = new Map();
  const document = {
    activeElement: null,
    get(id) { return nodes.get(id); },
    querySelector(selector) { return nodes.get(selector.slice(1)); },
    createElement(tag) { return new Element(document, '', tag); },
  };
  for (const id of ['settings-form', 'allowed-network', 'scope-mode', 'interface-select', 'retain-raw-xml',
    'mdns-enabled', 'mdns-status', 'ai-status', 'save-settings', 'settings-status', 'settings-errors',
    'settings-error-message', 'settings-error-list', 'reload-settings', 'discard-settings', 'interface-hint',
    'allowed-network-error', 'interface-error', 'mdns-error', 'manual-network-field', 'check-ai', 'build-status',
    'network-status', 'error-title', 'advanced', 'themePreference', 'textSizePreference']) {
    nodes.set(id, new Element(document, id, ['scope-mode', 'interface-select'].includes(id) ? 'select' : 'div'));
  }
  const get = id => nodes.get(id);
  for (const value of ['automatic', 'manual']) {
    const option = document.createElement('option'); option.value = value; get('scope-mode').append(option);
  }
  get('interface-hint').textContent = 'Automatic is recommended.';
  const settings = { revision: 1, allowed_network: '192.168.56.0/24', interface: 'saved-adapter',
    retain_raw_xml: false, mdns_enabled: false, ai_enabled: true };
  const status = { interface_choices: choices, mdns_available: true, allowed_network: '192.168.56.0/24',
    detected_network: '192.168.56.0/24', build: { build_id: 'fixture', contract_version: 3, source_changed: false } };
  const pending = deferred();
  const writes = [];
  let rejectedSave = false;
  let held = Boolean(hold);
  const request = async (path, options = {}) => {
    if (options.method === 'PATCH') {
      const submitted = JSON.parse(options.body); writes.push(submitted);
      if (rejectedSave) throw Object.assign(Error('The saved adapter is unavailable.'), { status: 422 });
      Object.assign(settings, submitted, { revision: settings.revision + 1 });
      return { ...settings };
    }
    if (held && path === '/api/' + hold) return pending.promise;
    return { ...(path === '/api/settings' ? settings : status) };
  };
  const window = { addEventListener() {}, confirm: () => true };
  vm.runInNewContext(source, { document, window, request, ollamaStatusText: () => 'Fixture readiness', console });
  return { get, settings, status, writes, rejectSave: value => { rejectedSave = value; },
    release() { held = false; pending.resolve({ ...(hold === 'settings' ? settings : status) }); },
    rejectLoad() { held = false; pending.reject(Error('Synthetic settings read failure')); } };
}

test('a failed settings read keeps editing unavailable and reload restores the saved values', async () => {
  const ui = fixture({ hold: 'settings' });
  ui.rejectLoad(); await settle();
  assert.equal(ui.get('scope-mode').disabled, true);
  assert.equal(ui.get('save-settings').disabled, true);
  assert.equal(ui.get('reload-settings').disabled, false);
  assert.equal(ui.get('reload-settings').hidden, false);
  assert.equal(ui.get('themePreference').disabled, false);
  assert.equal(ui.get('settings-form').getAttribute('aria-busy'), null);
  await ui.get('reload-settings').fire('click'); await settle();
  assert.equal(ui.get('scope-mode').disabled, false);
  assert.equal(ui.get('save-settings').disabled, false);
  assert.equal(ui.get('interface-select').value, 'saved-adapter');
  assert.equal(ui.writes.length, 0);
});

for (const choices of [[], ['other-adapter']]) {
  test(`an absent saved adapter survives unrelated saves and requires an explicit change (${choices.length} listed)`, async () => {
    const ui = fixture({ choices }); await settle();
    assert.equal(ui.get('interface-select').value, 'saved-adapter');
    assert.match(ui.get('interface-select').children.at(-1).textContent, /saved; not currently listed/);
    assert.match(ui.get('interface-hint').textContent, /Its choice is kept/);
    ui.rejectSave(true);
    ui.get('retain-raw-xml').checked = true;
    await ui.get('retain-raw-xml').fire('change');
    await ui.get('settings-form').fire('submit');
    assert.equal(ui.writes[0].interface, 'saved-adapter');
    assert.equal(ui.get('interface-select').value, 'saved-adapter');
    assert.equal(ui.get('retain-raw-xml').checked, true);
    assert.equal(ui.get('settings-errors').hidden, false);
    ui.rejectSave(false);
    ui.get('interface-select').value = '';
    await ui.get('interface-select').fire('change');
    await ui.get('settings-form').fire('submit');
    assert.equal(ui.writes[1].interface, null);
  });
}

for (const hold of ['settings', 'status']) {
  test(`configuration stays unavailable while ${hold} is loading without blocking appearance`, async () => {
    const ui = fixture({ hold });
    for (const id of ['scope-mode', 'allowed-network', 'interface-select', 'retain-raw-xml', 'mdns-enabled', 'save-settings']) {
      assert.equal(ui.get(id).disabled, true, id);
    }
    assert.equal(ui.get('settings-form').getAttribute('aria-busy'), 'true');
    assert.equal(ui.get('themePreference').disabled, false);
    assert.equal(ui.get('textSizePreference').disabled, false);
    ui.release(); await settle();
    assert.equal(ui.get('settings-form').getAttribute('aria-busy'), null);
    assert.equal(ui.get('allowed-network').disabled, false);
    assert.equal(ui.get('allowed-network').value, '192.168.56.0/24');
    ui.get('allowed-network').value = '192.168.57.0/24';
    await ui.get('allowed-network').fire('input');
    assert.match(ui.get('settings-status').textContent, /Unsaved/);
    assert.equal(ui.get('allowed-network').value, '192.168.57.0/24');
  });
}
