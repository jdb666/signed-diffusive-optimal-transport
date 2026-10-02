(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const LS = 'drreview.v1.';
  const ls = {
    get(k, d) { try { const v = localStorage.getItem(LS + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(LS + k, JSON.stringify(v)); } catch (e) { /* storage unavailable */ } },
  };

  const docEl = $('#doc');
  const blocks = $$('.blk', docEl);
  const order = new Map(blocks.map((b, i) => [b.id, i]));
  const byId = new Map(blocks.map((b) => [b.id, b]));
  // section of each block: the text of the last heading before it
  const secOf = new Map();
  {
    let cur = '';
    for (const b of blocks) {
      if (b.matches('h1, h2, h3')) cur = b.textContent.replace(/\s+/g, ' ').trim();
      secOf.set(b.id, cur);
    }
  }
  $('#ver').textContent = `version ${BUILD.hash} · ${BUILD.date}`;
  $('#file').textContent = BUILD.file;

  // ---------- logical text of a block: plain text, with each formula as $TeX$ ----------
  function toks(b) {
    if (b.__tok) return b.__tok;
    const out = [];
    let off = 0;
    const walk = (n) => {
      if (n.nodeType === 3) {
        const t = n.nodeValue;
        if (t) { out.push({ node: n, start: off, end: off + t.length, text: t }); off += t.length; }
        return;
      }
      if (n.nodeType !== 1) return;
      if (n.classList.contains('nosel')) return;
      if (n.classList.contains('katex')) {
        const ann = n.querySelector('annotation[encoding="application/x-tex"]');
        const tex = (ann ? ann.textContent : n.textContent).trim();
        const t = n.closest('.katex-display') ? `$$${tex}$$` : `$${tex}$`;
        out.push({ node: n, math: true, start: off, end: off + t.length, text: t });
        off += t.length;
        return;
      }
      for (const c of n.childNodes) walk(c);
    };
    walk(b);
    b.__tok = out;
    b.__text = out.map((t) => t.text).join('');
    return out;
  }
  const textOf = (b) => { toks(b); return b.__text; };

  function pointToOffset(b, node, offset, isEnd) {
    const T = toks(b);
    const el = node.nodeType === 1 ? node : node.parentElement;
    const kx = el && el.closest('.katex');
    if (kx && b.contains(kx)) {
      const t = T.find((x) => x.node === kx);
      if (t) return isEnd ? t.end : t.start;
    }
    if (node.nodeType === 3) {
      const t = T.find((x) => x.node === node);
      if (t) return t.start + Math.min(offset, t.text.length);
    }
    const child = node.childNodes && node.childNodes[offset];
    if (child) {
      for (const t of T) {
        if (t.node === child || child.contains(t.node) || (child.compareDocumentPosition(t.node) & Node.DOCUMENT_POSITION_FOLLOWING)) return t.start;
      }
      return textOf(b).length;
    }
    let last = 0;
    for (const t of T) if (node.contains(t.node) || (node.compareDocumentPosition(t.node) & Node.DOCUMENT_POSITION_PRECEDING)) last = t.end;
    return last;
  }
  const before = (n) => ({ node: n.parentNode, offset: Array.prototype.indexOf.call(n.parentNode.childNodes, n) });
  const after = (n) => ({ node: n.parentNode, offset: Array.prototype.indexOf.call(n.parentNode.childNodes, n) + 1 });
  function offsetToPoint(b, off, isEnd) {
    const T = toks(b);
    for (const t of T) {
      if (off < t.end || (isEnd && off === t.end)) {
        if (t.math) return isEnd ? after(t.node) : before(t.node);
        return { node: t.node, offset: Math.max(0, Math.min(t.text.length, off - t.start)) };
      }
    }
    const last = T[T.length - 1];
    if (!last) return { node: b, offset: 0 };
    return last.math ? after(last.node) : { node: last.node, offset: last.text.length };
  }
  function segRange(b, s, e) {
    const r = document.createRange();
    const a = offsetToPoint(b, s, false), z = offsetToPoint(b, e, true);
    r.setStart(a.node, a.offset);
    r.setEnd(z.node, z.offset);
    return r;
  }

  // ---------- selection -> segments ----------
  function readSelection() {
    const sel = window.getSelection();
    if (!sel || sel.rangeCount === 0 || sel.isCollapsed) return null;
    const r = sel.getRangeAt(0);
    if (!r.intersectsNode(docEl)) return null;
    const segs = [];
    for (const b of blocks) {
      if (!r.intersectsNode(b)) continue;
      const T = textOf(b);
      const s = b.contains(r.startContainer) ? pointToOffset(b, r.startContainer, r.startOffset, false) : 0;
      const e = b.contains(r.endContainer) ? pointToOffset(b, r.endContainer, r.endOffset, true) : T.length;
      if (e > s && T.slice(s, e).trim()) {
        segs.push({ block: b.id, lines: b.dataset.lines || '', start: s, end: e, text: T.slice(s, e), before: T.slice(Math.max(0, s - 32), s), after: T.slice(e, e + 32) });
      }
    }
    return segs.length ? { segments: segs, rect: lastRect(r) } : null;
  }
  function lastRect(r) {
    const rs = r.getClientRects();
    return rs.length ? rs[rs.length - 1] : r.getBoundingClientRect();
  }
  function linesOf(segs) {
    const a = segs[0].lines.split('-')[0], z = segs[segs.length - 1].lines.split('-').pop();
    return a === z ? a : `${a}–${z}`;
  }

  // ---------- anchoring a stored mark in the current text ----------
  function anchor(m) {
    const out = [];
    for (const sg of m.segments || []) {
      let b = byId.get(sg.block), s = sg.start, e = sg.end;
      if (!b || textOf(b).slice(s, e) !== sg.text) {
        const find = (bb, withCtx) => {
          const T = textOf(bb);
          if (withCtx) {
            const k = T.indexOf((sg.before || '') + sg.text + (sg.after || ''));
            if (k >= 0) return { b: bb, s: k + (sg.before || '').length };
            return null;
          }
          const k = T.indexOf(sg.text);
          return k >= 0 ? { b: bb, s: k } : null;
        };
        let f = (b && find(b, true)) || null;
        if (!f) for (const bb of blocks) { f = find(bb, true); if (f) break; }
        if (!f && b) f = find(b, false);
        if (!f && sg.text.length >= 12) for (const bb of blocks) { f = find(bb, false); if (f) break; }
        if (!f) return null;
        b = f.b; s = f.s; e = f.s + sg.text.length;
      }
      try { out.push({ b, s, e, range: segRange(b, s, e) }); } catch (err) { return null; }
    }
    return out.length ? out : null;
  }

  // ---------- highlights ----------
  const HL = typeof CSS !== 'undefined' && CSS.highlights && typeof Highlight === 'function';
  let marks = [];
  let focusId = null;
  let pending = null;
  function paint() {
    const groups = { unclear: [], wrong: [], awkward: [], remove: [], other: [], done: [], focus: [], pending: [] };
    for (const m of marks) {
      if (!m.__a) continue;
      const key = m.status === 'open' || !m.status ? (groups[m.kind] ? m.kind : 'other') : 'done';
      for (const x of m.__a) {
        groups[key].push(x.range);
        if (m.id === focusId) groups.focus.push(x.range);
      }
    }
    if (pending && pending.ranges) groups.pending.push(...pending.ranges);
    if (HL) {
      for (const [k, rs] of Object.entries(groups)) CSS.highlights.set('mk-' + k, new Highlight(...rs));
    } else {
      $$('.fb-unclear, .fb-wrong, .fb-awkward, .fb-remove, .fb-other', docEl).forEach((b) => b.classList.remove('fb-unclear', 'fb-wrong', 'fb-awkward', 'fb-remove', 'fb-other'));
      for (const m of marks) if (m.__a && (m.status || 'open') === 'open') for (const x of m.__a) x.b.classList.add('fb-' + (m.kind || 'other'));
    }
  }

  // ---------- math inside quotes and replies ----------
  function richText(el, s) {
    el.replaceChildren();
    const parts = String(s || '').split(/(\$\$[\s\S]+?\$\$|\$[^$]+?\$)/g);
    for (const p of parts) {
      if (!p) continue;
      const m = p.match(/^\$\$([\s\S]+)\$\$$/) || p.match(/^\$([^$]+)\$$/);
      if (m && window.katex) {
        const span = document.createElement('span');
        try { window.katex.render(m[1], span, { throwOnError: false, displayMode: false, strict: 'ignore', trust: false, maxExpand: 500, macros: Object.assign({}, BUILD.macros) }); }
        catch (e) { span.textContent = p; }
        el.appendChild(span);
      } else {
        el.appendChild(document.createTextNode(p));
      }
    }
  }

  // ---------- panel state (used by the first render) ----------
  let filter = ls.get('filter', 'all');
  const KIND = { unclear: 'Unclear', wrong: 'Makes no sense', awkward: 'Awkward', remove: 'Remove', other: 'Other' };
  const STATUS = { open: 'Open', rewritten: 'Rewritten', answered: 'Answered', kept: 'Kept as is' };

  // ---------- storage: the page database, or this browser as a fallback ----------
  let store = null;
  let storeReady;
  const localStore = {
    kind: 'local',
    _all() { return ls.get('marks', []); },
    _save(a) { ls.set('marks', a); this._emit(); },
    _subs: [],
    _emit() { const a = this._all(); this._subs.forEach((f) => f(a)); },
    async add(d) { const a = this._all(); const id = 'm' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); a.push({ id, ...d }); this._save(a); return { id }; },
    async update(id, d) { const a = this._all().map((m) => (m.id === id ? { ...m, ...d } : m)); this._save(a); },
    async remove(id) { this._save(this._all().filter((m) => m.id !== id)); },
    subscribe(f) { this._subs.push(f); f(this._all()); return () => {}; },
  };
  function dbStore(db) {
    const col = db.collection('marks');
    return {
      kind: 'db',
      add: (d) => col.add(d),
      update: (id, d) => col.doc(id).update(d),
      remove: (id) => col.doc(id).delete(),
      subscribe: (f, onErr) => col.onSnapshot((snap) => f(snap.docs.map((x) => Object.assign({ id: x.id }, x.data()))), onErr),
    };
  }
  const note = (t) => { $('#store-note').textContent = t; };
  storeReady = (async () => {
    await Promise.resolve();
    let db = null;
    try { db = window.claude && typeof window.claude.use === 'function' ? await window.claude.use('db') : null; } catch (e) { db = null; }
    if (db) {
      store = dbStore(db);
    } else {
      store = localStore;
      note('This view cannot reach the shared store, so marks stay in this browser. Open the page on claude.ai, or use "Copy marks for Claude" and paste the text into the terminal.');
    }
    store.subscribe(onMarks, (e) => {
      note(e && e.code === 'revoked' ? 'Access to the marks ended for this view. Reload the page.' : 'The marks could not be loaded. Reload the page to try again.');
    });
  })();

  function onMarks(list) {
    marks = list.slice().sort((a, b) => {
      const pa = pos(a), pb = pos(b);
      return pa[0] - pb[0] || pa[1] - pb[1] || String(a.createdAt).localeCompare(String(b.createdAt));
    });
    for (const m of marks) m.__a = anchor(m);
    paint();
    renderPanel();
  }
  function pos(m) {
    const a = m.__a || anchor(m);
    if (a && a.length) return [order.get(a[0].b.id), a[0].s];
    const s = (m.segments || [])[0];
    return [s && order.has(s.block) ? order.get(s.block) : 1e9, s ? s.start : 0];
  }

  // ---------- the mark bar ----------
  const bar = $('#markbar'), more = $('#mb-more'), noteEl = $('#mb-note');
  let kind = null;
  function openBar(p) {
    pending = { segments: p.segments, ranges: p.segments.map((s) => segRange(byId.get(s.block), s.start, s.end)) };
    kind = null;
    $$('.kbtn', bar).forEach((b) => b.setAttribute('aria-pressed', 'false'));
    more.hidden = true;
    noteEl.value = '';
    richText($('#mb-quote'), p.segments.map((s) => s.text).join(' … '));
    bar.hidden = false;
    placeBar(p.rect);
    paint();
  }
  function placeBar(rect) {
    if (innerWidth <= 640) { bar.style.left = ''; bar.style.top = ''; return; }
    const w = bar.offsetWidth || 380;
    const left = Math.min(Math.max(12, rect.left + scrollX - 20), scrollX + innerWidth - w - 12);
    let top = rect.bottom + scrollY + 10;
    if (rect.bottom + 240 > innerHeight) top = Math.max(scrollY + 70, rect.top + scrollY - (bar.offsetHeight || 150) - 10);
    bar.style.left = left + 'px';
    bar.style.top = top + 'px';
  }
  function closeBar() {
    bar.hidden = true;
    pending = null;
    kind = null;
    paint();
  }
  $$('.kbtn', bar).forEach((b) => b.addEventListener('click', () => {
    kind = b.dataset.kind;
    $$('.kbtn', bar).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    more.hidden = false;
    noteEl.focus({ preventScroll: true });
  }));
  $('#mb-cancel').addEventListener('click', () => { closeBar(); window.getSelection().removeAllRanges(); });
  noteEl.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); save(); }
    if (e.key === 'Escape') { e.preventDefault(); closeBar(); }
  });
  $('#mb-save').addEventListener('click', save);
  async function save() {
    if (!pending || !kind) return;
    const segs = pending.segments;
    const data = {
      kind,
      note: noteEl.value.trim(),
      quote: segs.map((s) => s.text).join(' … '),
      segments: segs,
      lines: linesOf(segs),
      section: secOf.get(segs[0].block) || '',
      status: 'open',
      reply: '',
      build: BUILD.hash,
      createdAt: new Date().toISOString(),
    };
    const btn = $('#mb-save');
    btn.disabled = true;
    try {
      await storeReady;
      await store.add(data);
      toast('Mark saved');
      closeBar();
      window.getSelection().removeAllRanges();
    } catch (e) {
      toast(e && e.code === 'invalid_argument' ? 'You can read the marks but not add new ones. Ask the owner for Contributor access.' : e && e.code === 'quota_exceeded' ? 'The store is full. Delete handled marks, then save again.' : 'The mark was not saved. Try again.');
    } finally {
      btn.disabled = false;
    }
  }
  let selTimer = 0;
  function maybeOpen() {
    clearTimeout(selTimer);
    selTimer = setTimeout(() => {
      if (!bar.hidden && bar.contains(document.activeElement)) return;
      const p = readSelection();
      if (p) openBar(p);
    }, 60);
  }
  docEl.addEventListener('mouseup', maybeOpen);
  docEl.addEventListener('touchend', () => setTimeout(maybeOpen, 250));
  docEl.addEventListener('keyup', (e) => { if (e.shiftKey) maybeOpen(); });
  document.addEventListener('mousedown', (e) => {
    if (!bar.hidden && !bar.contains(e.target) && more.hidden) closeBar();
  });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !bar.hidden) closeBar(); });

  // clicking a highlighted passage focuses its mark
  docEl.addEventListener('click', (e) => {
    if (!window.getSelection().isCollapsed) return;
    let node, off;
    if (document.caretPositionFromPoint) { const c = document.caretPositionFromPoint(e.clientX, e.clientY); if (c) { node = c.offsetNode; off = c.offset; } }
    else if (document.caretRangeFromPoint) { const c = document.caretRangeFromPoint(e.clientX, e.clientY); if (c) { node = c.startContainer; off = c.startOffset; } }
    if (!node) return;
    const b = (node.nodeType === 1 ? node : node.parentElement).closest('.blk');
    if (!b) return;
    const o = pointToOffset(b, node, off, false);
    const hit = marks.find((m) => m.__a && m.__a.some((x) => x.b === b && o >= x.s && o <= x.e));
    if (hit) focusMark(hit.id, true);
  });

  // ---------- the panel ----------
  function renderPanel() {
    const box = $('#marks');
    box.replaceChildren();
    const open = marks.filter((m) => (m.status || 'open') === 'open').length;
    const done = marks.length - open;
    $('#tally').textContent = marks.length ? `${open} open · ${done} handled` : '';
    $('#count-pill').textContent = String(open);
    $$('.filters button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.f === filter)));
    const shown = marks.filter((m) => filter === 'all' || (filter === 'open') === ((m.status || 'open') === 'open'));
    $('#empty').hidden = shown.length > 0;
    $('#empty').textContent = marks.length ? 'No mark matches this filter.' : 'No marks yet. Select a passage in the text to add one.';
    for (const m of shown) box.appendChild(card(m));
  }
  function el(tag, cls, text) { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function card(m) {
    const st = m.status || 'open';
    const c = el('article', 'mk' + (m.id === focusId ? ' focus' : ''));
    c.dataset.id = m.id;
    const top = el('div', 'mk-top');
    top.append(el('span', 'chip c-' + (KIND[m.kind] ? m.kind : 'other'), KIND[m.kind] || 'Other'));
    top.append(el('span', 'chip ' + (st === 'open' ? 'c-open' : 'c-done'), STATUS[st] || st));
    top.append(el('span', 'mk-loc', m.lines ? 'line ' + m.lines : ''));
    c.append(top);
    if (m.section) c.append(el('p', 'mk-sec', m.section));
    const q = el('blockquote', 'mk-q');
    richText(q, m.quote);
    c.append(q);
    if (!m.__a) c.append(el('p', 'mk-gone', m.build && m.build !== BUILD.hash ? 'This passage is no longer in the text. It was marked on an earlier version.' : 'This passage could not be found in the text.'));
    const n = el('p', 'mk-note' + (m.note ? '' : ' none'), m.note || 'No comment.');
    c.append(n);
    if (m.reply) {
      const r = el('div', 'mk-reply');
      r.append(el('span', 'who', 'Claude'));
      const body = el('span');
      richText(body, m.reply);
      r.append(body);
      c.append(r);
    }
    const acts = el('div', 'mk-actions');
    const b1 = el('button', 'btn small', 'Show in text');
    b1.type = 'button';
    b1.disabled = !m.__a;
    b1.addEventListener('click', () => showInText(m));
    const b2 = el('button', 'btn small', m.note ? 'Edit comment' : 'Add comment');
    b2.type = 'button';
    b2.addEventListener('click', () => editNote(c, m));
    acts.append(b1, b2);
    if (st !== 'open') {
      const b3 = el('button', 'btn small', 'Reopen');
      b3.type = 'button';
      b3.addEventListener('click', () => write(() => store.update(m.id, { status: 'open' }), 'Mark reopened'));
      acts.append(b3);
    }
    const del = el('button', 'btn link', 'Delete');
    del.type = 'button';
    del.addEventListener('click', () => {
      acts.replaceChildren(el('span', 'confirm', 'Delete this mark?'));
      const yes = el('button', 'btn small', 'Delete'); yes.type = 'button';
      const no = el('button', 'btn small', 'Keep'); no.type = 'button';
      yes.addEventListener('click', () => write(() => store.remove(m.id), 'Mark deleted'));
      no.addEventListener('click', renderPanel);
      acts.append(yes, no);
      no.focus();
    });
    acts.append(del);
    c.append(acts);
    c.addEventListener('mouseenter', () => { if (focusId !== m.id) { focusId = m.id; paint(); } });
    return c;
  }
  function editNote(c, m) {
    const box = el('div', 'edit-note');
    const ta = el('textarea');
    ta.id = 'edit-' + m.id;
    ta.value = m.note || '';
    ta.setAttribute('aria-label', 'Comment for Claude');
    const row = el('div', 'mk-actions');
    const ok = el('button', 'btn small primary', 'Save comment'); ok.type = 'button';
    const cancel = el('button', 'btn small', 'Cancel'); cancel.type = 'button';
    ok.addEventListener('click', () => write(() => store.update(m.id, { note: ta.value.trim(), updatedAt: new Date().toISOString() }), 'Comment saved'));
    cancel.addEventListener('click', renderPanel);
    ta.addEventListener('keydown', (e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); ok.click(); } });
    row.append(ok, cancel);
    box.append(ta, row);
    const n = c.querySelector('.mk-note');
    n.replaceWith(box);
    ta.focus();
  }
  async function write(fn, okMsg) {
    try { await storeReady; await fn(); toast(okMsg); }
    catch (e) { toast(e && e.code === 'invalid_argument' ? 'You can read the marks but not change them.' : 'The change was not saved. Try again.'); renderPanel(); }
  }
  function showInText(m) {
    if (!m.__a) return;
    focusMark(m.id, false);
    const b = m.__a[0].b;
    b.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    b.classList.remove('flash'); void b.offsetWidth; b.classList.add('flash');
    if (innerWidth <= 980) togglePanel(false);
  }
  function focusMark(id, scrollCard) {
    focusId = id;
    paint();
    $$('.mk').forEach((c) => c.classList.toggle('focus', c.dataset.id === id));
    if (scrollCard) {
      if (innerWidth <= 980) togglePanel(true);
      const c = $(`.mk[data-id="${CSS.escape(id)}"]`);
      if (c) c.scrollIntoView({ block: 'nearest' });
    }
  }
  $$('.filters button').forEach((b) => b.addEventListener('click', () => { filter = b.dataset.f; ls.set('filter', filter); renderPanel(); }));

  // ---------- mobile drawer ----------
  const panel = $('#panel'), tgl = $('#panel-toggle');
  function togglePanel(open) {
    const on = open == null ? !panel.classList.contains('open') : open;
    panel.classList.toggle('open', on);
    tgl.setAttribute('aria-expanded', String(on));
  }
  tgl.addEventListener('click', () => togglePanel());
  $('#panel-close').addEventListener('click', () => togglePanel(false));

  // ---------- copy for Claude ----------
  $('#copy-btn').addEventListener('click', () => {
    const open = marks.filter((m) => (m.status || 'open') === 'open');
    const lines = [`Marks on ${BUILD.file} (version ${BUILD.hash}): ${open.length} open`];
    open.forEach((m, i) => {
      lines.push('', `${i + 1}. [${KIND[m.kind] || 'Other'}] line ${m.lines}${m.section ? ' (' + m.section + ')' : ''}`);
      lines.push(`   "${m.quote}"`);
      if (m.note) lines.push(`   Comment: ${m.note}`);
    });
    const text = lines.join('\n');
    const fallback = () => {
      const box = $('#copy-fallback');
      box.hidden = false;
      box.value = text;
      box.focus();
      box.select();
      toast('Select all and copy the text below the marks.');
    };
    try {
      navigator.clipboard.writeText(text).then(() => toast(`Copied ${open.length} open mark${open.length === 1 ? '' : 's'}`), fallback);
    } catch (e) { fallback(); }
  });

  let toastTimer = 0;
  function toast(t) {
    const x = $('#toast');
    x.textContent = t;
    x.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { x.hidden = true; }, 2600);
  }

})();
