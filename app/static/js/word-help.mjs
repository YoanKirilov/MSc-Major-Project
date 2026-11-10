import { WORD_DEFINITIONS, explainableWords } from './word-definitions.mjs?v=20261106';

const skip = 'a,button,label,summary,input,select,textarea,code,pre,kbd,samp,script,style,svg,[contenteditable],[role="button"],[role="status"],[role="alert"],[aria-live],[data-no-word-help],.word-help-popup,#report-export-dialog,#report-glossary';
const blockSelector = 'p,li,dt,dd,td,th,h1,h2,h3,h4,h5,h6';

export function enhanceWordHelp(root, document = root.ownerDocument) {
  // Enhance ordinary text nodes with native help buttons, preserving the displayed words and
  // leaving existing controls, links and code untouched.
  if (!root || root.nodeType !== 1 || root.closest(skip)) return;
  const walker = document.createTreeWalker(root, 4);
  const nodes = [];
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    if (node.parentElement && !node.parentElement.closest(skip)) nodes.push(node);
  }
  const seen = new Map();
  for (const node of nodes) {
    const block = node.parentElement.closest(blockSelector) || node.parentElement;
    if (!seen.has(block)) seen.set(block, new Set([...block.querySelectorAll('.word-help')].map(button => button.dataset.wordHelp)));
    const used = seen.get(block);
    const matches = explainableWords(node.data).filter(match => {
      if (used.has(match.term.key)) return false;
      used.add(match.term.key);
      return true;
    }).slice(0, 16);
    if (!matches.length) continue;
    const fragment = document.createDocumentFragment();
    let end = 0;
    for (const match of matches) {
      fragment.append(document.createTextNode(node.data.slice(end, match.index)));
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'word-help';
      button.dataset.wordHelp = match.term.key;
      button.setAttribute('aria-describedby', `word-definition-${match.term.key}`);
      button.textContent = match.text;
      fragment.append(button);
      end = match.index + match.text.length;
    }
    fragment.append(document.createTextNode(node.data.slice(end)));
    node.replaceWith(fragment);
  }
}

export function installWordHelp(document, window) {
  // Install the shared explanations once and connect them to the term buttons, so keyboard
  // focus and pointer use reach the same help text.
  const main = document.querySelector('main');
  if (!main || main.dataset.wordHelpReady) return;
  main.dataset.wordHelpReady = 'true';
  const popups = new Map();
  for (const term of WORD_DEFINITIONS) {
    const popup = document.createElement('div');
    popup.className = 'word-help-popup';
    popup.id = `word-definition-${term.key}`;
    popup.setAttribute('role', 'tooltip');
    popup.setAttribute('popover', 'manual');
    popup.hidden = true;
    const title = document.createElement('strong');
    title.textContent = term.title;
    const meaning = document.createElement('span');
    meaning.textContent = term.description;
    popup.append(title, meaning);
    document.body.append(popup);
    popups.set(term.key, popup);
  }
  let active = null;
  let visible = null;
  let pinned = false;
  let hoveredButton = null;
  let hoveredPopup = false;
  let timer;
  const trigger = target => target?.closest?.('.word-help');
  function position() {
    if (!active?.isConnected) { close(); return; }
    const rect = active.getBoundingClientRect();
    const viewport = window.visualViewport;
    const left = viewport?.offsetLeft || 0;
    const top = viewport?.offsetTop || 0;
    const width = viewport?.width || window.innerWidth;
    const height = viewport?.height || window.innerHeight;
    if (rect.bottom <= top || rect.top >= top + height || rect.right <= left || rect.left >= left + width) {
      close();
      return;
    }
    visible.style.maxWidth = `${Math.max(0, Math.min(352, width - 24))}px`;
    visible.style.maxHeight = `${Math.max(0, height - 24)}px`;
    const box = visible.getBoundingClientRect();
    const x = Math.max(left + 12, Math.min(rect.left, left + width - box.width - 12));
    const below = rect.bottom + 6;
    const preferred = below + box.height <= top + height - 12 ? below : rect.top - box.height - 6;
    const y = Math.max(top + 12, Math.min(preferred, top + height - box.height - 12));
    visible.style.left = `${x}px`;
    visible.style.top = `${y}px`;
  }
  function close() {
    window.clearTimeout(timer);
    if (visible) {
      if (visible.hidePopover && visible.matches(':popover-open')) visible.hidePopover();
      visible.hidden = true;
    }
    active = visible = null;
    pinned = false;
    hoveredButton = null;
    hoveredPopup = false;
  }
  function show(button) {
    window.clearTimeout(timer);
    if (active === button) return;
    close();
    const popup = popups.get(button.dataset.wordHelp);
    if (!popup) return;
    active = button;
    visible = popup;
    popup.hidden = false;
    if (popup.showPopover) popup.showPopover();
    else (button.closest('dialog') || document.body).append(popup);
    position();
  }
  function leave() {
    window.clearTimeout(timer);
    timer = window.setTimeout(() => {
      if (!pinned && document.activeElement !== active && !hoveredPopup && hoveredButton !== active) close();
    }, 180);
  }
  main.addEventListener('pointerover', event => {
    if (event.pointerType === 'touch') return;
    const button = trigger(event.target);
    if (button && !button.contains(event.relatedTarget)) { show(button); hoveredButton = button; }
  });
  main.addEventListener('pointerout', event => {
    const button = trigger(event.target);
    if (button && !button.contains(event.relatedTarget)) { hoveredButton = null; leave(); }
  });
  main.addEventListener('focusin', event => { const button = trigger(event.target); if (button) show(button); });
  main.addEventListener('focusout', event => { if (trigger(event.target)) { pinned = false; leave(); } });
  main.addEventListener('click', event => {
    const button = trigger(event.target);
    if (!button) return;
    if (active === button && pinned) close();
    else { show(button); pinned = true; }
  });
  for (const popup of popups.values()) {
    popup.addEventListener('pointerenter', () => { hoveredPopup = true; window.clearTimeout(timer); });
    popup.addEventListener('pointerleave', () => { hoveredPopup = false; leave(); });
  }
  document.addEventListener('pointerdown', event => {
    if (active && !active.contains(event.target) && !visible.contains(event.target)) close();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && active) {
      event.preventDefault();
      event.stopPropagation();
      close();
    }
  }, true);
  window.addEventListener('resize', () => { if (active) position(); });
  window.visualViewport?.addEventListener('resize', () => { if (active) position(); });
  document.addEventListener('scroll', event => {
    if (active && event.target !== visible) position();
  }, true);
  main.addEventListener('toggle', () => { if (active && !active.getClientRects().length) close(); }, true);
  enhanceWordHelp(main, document);
  let queued = false;
  const pending = new Set();
  const observer = new window.MutationObserver(records => {
    for (const record of records) {
      const node = record.target.nodeType === 1 ? record.target : record.target.parentElement;
      if (node && !node.closest(skip)) pending.add(node);
    }
    if (queued || !pending.size) return;
    queued = true;
    window.queueMicrotask(() => {
      queued = false;
      const nodes = [...pending];
      pending.clear();
      for (const node of nodes) if (main.contains(node)) enhanceWordHelp(node, document);
      if (active && (!active.isConnected || !active.getClientRects().length)) close();
    });
  });
  observer.observe(main, { childList: true, subtree: true, characterData: true });
  return { close, observer };
}

if (typeof document !== 'undefined') installWordHelp(document, window);
