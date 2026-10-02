// Convert the standalone note (dr_geodesics.tex) to HTML blocks that keep their source line numbers.
// Handles exactly the constructs the note uses; anything unknown is left visible so it can be fixed.
import fs from 'fs';
import katex from 'katex';

export function convertTex(texPath) {
  const src = fs.readFileSync(texPath, 'utf8');
  const aux = fs.readFileSync(texPath.replace(/\.tex$/, '.aux'), 'utf8');
  const L = src.split('\n');
  const problems = [];

  // ---------- labels (cleveref entries of the .aux) ----------
  const labels = {};
  for (const m of aux.matchAll(/\\newlabel\{([^}]+)@cref\}\{\{\[([^\]]*)\]\[[^\]]*\]\[[^\]]*\]([^}]*)\}/g)) {
    labels[m[1]] = { type: m[2], num: m[3] };
  }
  const CREF = {
    section: ['Section', 'Sections'], subsection: ['Section', 'Sections'], subsubsection: ['Section', 'Sections'],
    appendix: ['Appendix', 'Appendices'], subappendix: ['Appendix', 'Appendices'],
    lemma: ['Lemma', 'Lemmas'], proposition: ['Proposition', 'Propositions'], corollary: ['Corollary', 'Corollaries'],
    definition: ['Definition', 'Definitions'], remark: ['Remark', 'Remarks'], table: ['Table', 'Tables'],
    equation: ['Equation', 'Equations'], figure: ['Figure', 'Figures'],
  };
  const aid = (k) => 'lbl-' + k.replace(/[^A-Za-z0-9_-]/g, '-');
  function crefText(keys) {
    const groups = [];
    for (const k of keys) {
      const it = labels[k];
      if (!it) problems.push('unknown label ' + k);
      const type = it ? it.type : '?', num = it ? it.num : '??';
      const g = groups[groups.length - 1];
      if (g && g.type === type) g.items.push({ k, num }); else groups.push({ type, items: [{ k, num }] });
    }
    const join = (a) => (a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
    return join(groups.map((g) => {
      const [one, many] = CREF[g.type] || [g.type, g.type + 's'];
      const nums = g.items.map(({ k, num }) => `<a class="ref" href="#${aid(k)}">${g.type === 'equation' ? '(' + num + ')' : num}</a>`);
      return `${g.items.length > 1 ? many : one}\u00a0${join(nums)}`;
    }));
  }

  // ---------- math ----------
  const MACROS = {
    '\\R': '\\mathbb R', '\\T': '\\mathbb T', '\\one': '\\mathbf 1', '\\dx': '\\Delta x', '\\Kset': '\\mathcal K',
    '\\prox': '\\operatorname{prox}', '\\ip': '\\langle #1,#2\\rangle',
  };
  function math(tex, display, tag) {
    let t = tex.trim();
    if (tag) t += `\\tag{${tag}}`;
    try {
      return katex.renderToString(t, { displayMode: display, throwOnError: true, strict: 'ignore', macros: { ...MACROS } });
    } catch (e) {
      problems.push('KaTeX: ' + e.message.split('\n')[0] + ' in ' + t.slice(0, 80));
      return `<code class="tex-error">${esc(t)}</code>`;
    }
  }
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

  // ---------- bibliography labels ----------
  const bibLabel = {};
  for (const m of src.matchAll(/\\bibitem\[([^\]]*)\]\{([^}]*)\}/g)) bibLabel[m[2]] = m[1];

  // ---------- inline text ----------
  let fnCount = 0;
  const pendingFn = [];       // footnotes met in the current block, emitted right after it
  function conv(s) {
    const ph = [];
    const put = (h) => `\u0000${ph.push(h) - 1}\u0000`;
    s = s.replace(/\\\(([\s\S]*?)\\\)/g, (_, t) => put(math(t, false)));
    const fnStart = pendingFn.length;
    const out = parse(s);
    const restore = (x) => x.replace(/\u0000(\d+)\u0000/g, (_, i) => ph[+i]);
    for (let k = fnStart; k < pendingFn.length; k++) pendingFn[k].html = restore(parse(pendingFn[k].raw));
    return restore(out);
  }
  function parse(s) {
    let i = 0, out = '';
    const skipSp = () => { while (s[i] === ' ') i++; };
    const arg = () => {
      skipSp();
      if (s[i] !== '{') return '';
      let d = 0; const st = i;
      for (; i < s.length; i++) {
        if (s[i] === '{') d++;
        else if (s[i] === '}') { d--; if (d === 0) { i++; return s.slice(st + 1, i - 1); } }
      }
      return s.slice(st + 1);
    };
    const opt = () => {
      skipSp();
      if (s[i] !== '[') return null;
      let d = 0; const st = i;
      for (; i < s.length; i++) {
        if (s[i] === '[') d++;
        else if (s[i] === ']') { d--; if (d === 0) { i++; return s.slice(st + 1, i - 1); } }
      }
      return s.slice(st + 1);
    };
    const ACC = { '"': { u: 'ü', o: 'ö', a: 'ä', e: 'ë', i: 'ï' }, "'": { e: 'é', a: 'á', o: 'ó', i: 'í', u: 'ú' }, '`': { e: 'è', a: 'à' }, '^': { e: 'ê', o: 'ô' } };
    while (i < s.length) {
      const c = s[i];
      if (c === '\u0000') { const j = s.indexOf('\u0000', i + 1); out += s.slice(i, j + 1); i = j + 1; continue; }
      if (c === '\\') {
        const m = /^\\([A-Za-z]+\*?|.)/.exec(s.slice(i));
        const name = m[1];
        i += m[0].length;
        switch (name) {
          case 'emph': out += '<em>' + parse(arg()) + '</em>'; break;
          case 'textbf': out += '<strong>' + parse(arg()) + '</strong>'; break;
          case 'textup': case 'textrm': case 'textnormal': out += parse(arg()); break;
          case 'textsf': out += '<span class="sf">' + parse(arg()) + '</span>'; break;
          case 'kind': out += '<span class="kind">[' + parse(arg()) + ']</span>'; break;
          case 'nolinkurl': case 'texttt': case 'url': out += '<code>' + esc(arg()) + '</code>'; break;
          case 'texorpdfstring': { const a = arg(); arg(); out += parse(a); break; }
          case 'label': arg(); break;
          case 'footnote': { const n = ++fnCount; pendingFn.push({ n, raw: arg() }); out += `<sup class="fnref nosel">${n}</sup>`; break; }
          case 'cref': case 'Cref': out += crefText(arg().split(',').map((x) => x.trim())); break;
          case 'eqref': { const k = arg().trim(); out += `<a class="ref" href="#${aid(k)}">(${labels[k] ? labels[k].num : '??'})</a>`; break; }
          case 'ref': { const k = arg().trim(); out += `<a class="ref" href="#${aid(k)}">${labels[k] ? labels[k].num : '??'}</a>`; break; }
          case 'S': out += '§'; break;
          case 'cite': {
            const o = opt();
            const keys = arg().split(',').map((x) => x.trim());
            out += '[' + keys.map((k) => `<a class="ref" href="#bib-${k}">${bibLabel[k] || k}</a>`).join(', ') + (o ? ', ' + parse(o) : '') + ']';
            break;
          }
          case 'c': { const a = s[i] === '{' ? arg() : s[i++]; out += a === 'c' ? 'ç' : a; break; }
          case '"': case "'": case '`': case '^': { const a = s[i] === '{' ? arg() : s[i++]; out += (ACC[name] && ACC[name][a]) || a; break; }
          case ',': out += '\u2009'; break;
          case ' ': out += ' '; break;
          case '%': out += '%'; break;
          case '&': out += '&amp;'; break;
          case '_': out += '_'; break;
          case '#': out += '#'; break;
          case '\\': opt(); out += '<br>'; break;
          case 'ldots': case 'dots': out += '…'; break;
          case 'newblock': out += ' '; break;
          case 'quad': case 'qquad': out += ' '; break;
          case 'large': case 'small': case 'normalsize': case 'centering': case 'raggedright': break;
          default:
            problems.push('unknown command \\' + name);
            out += esc('\\' + name);
        }
        continue;
      }
      if (c === '~') { out += '\u00a0'; i++; continue; }
      if (s.startsWith('---', i)) { out += '—'; i += 3; continue; }
      if (s.startsWith('--', i)) { out += '–'; i += 2; continue; }
      if (s.startsWith('``', i)) { out += '“'; i += 2; continue; }
      if (s.startsWith("''", i)) { out += '”'; i += 2; continue; }
      if (c === '{' || c === '}') { i++; continue; }
      out += c === '<' ? '&lt;' : c === '>' ? '&gt;' : c === '&' ? '&amp;' : c;
      i++;
    }
    return out;
  }

  // ---------- the title block ----------
  const pre = L.slice(0, L.findIndex((l) => l.includes('\\begin{document}'))).join('\n');
  const grab = (cmd) => {
    const k = pre.indexOf('\\' + cmd + '{');
    if (k < 0) return null;
    let d = 0, j = k + cmd.length + 1;
    const st = j;
    for (; j < pre.length; j++) { if (pre[j] === '{') d++; else if (pre[j] === '}') { d--; if (d === 0) break; } }
    const line = pre.slice(0, k).split('\n').length;
    return { text: pre.slice(st + 1, j), line, end: pre.slice(0, j).split('\n').length };
  };

  // ---------- the body ----------
  const body = [];            // html pieces
  const blocks = [];          // {id, lines, sec}
  let nb = 0;
  const newId = () => 'b' + (++nb);
  let curSec = '';
  const emit = (h) => body.push(h);
  function block(tag, cls, a, b, inner, extra = '') {
    const id = newId();
    blocks.push({ id, lines: [a, b], sec: curSec });
    emit(`<${tag} class="blk ${cls}" id="${id}" data-l="${a}" data-lines="${a}-${b}"${extra}>${inner}</${tag}>`);
    while (pendingFn.length) {
      const f = pendingFn.shift();
      const fid = newId();
      blocks.push({ id: fid, lines: [a, b], sec: curSec });
      emit(`<p class="blk fn" id="${fid}" data-l="${a}" data-lines="${a}-${b}"><sup class="nosel">${f.n}</sup> ${f.html}</p>`);
    }
    return id;
  }

  const title = grab('title'), author = grab('author'), date = grab('date');
  if (title) {
    const [main, sub] = title.text.split(/\\\\\[4pt\]/);
    emit('<header class="doc-title">');
    block('h1', 'title', title.line, title.line + 1, conv(main.replace(/\\\\\s*/g, ' ')));
    if (sub) block('p', 'subtitle', title.end, title.end, conv(sub.replace(/\\large\s*/, '')));
    if (author) block('p', 'authors', author.line, author.line, author.text.split('\\and').map((a) => conv(a.trim())).join(' · '));
    if (date) block('p', 'date', date.line, date.line, conv(date.text.replace('\\today', new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }))));
    emit('</header>');
  }

  const start = L.findIndex((l) => l.includes('\\begin{document}')) + 1;
  const stop = L.findIndex((l) => l.includes('\\end{document}'));
  let para = null, lead = '', cont = false;
  const stack = [];           // {kind:'list', type, style, n} | {kind:'thm'}
  let sec = 0, sub = 0, appendix = false;
  const THM = { lemma: ['Lemma', 'plain'], proposition: ['Proposition', 'plain'], corollary: ['Corollary', 'plain'], definition: ['Definition', 'def'], remark: ['Remark', 'rem'] };

  const strip = (l) => { let o = ''; for (let k = 0; k < l.length; k++) { if (l[k] === '%' && l[k - 1] !== '\\') break; o += l[k]; } return o; };
  const inItem = () => stack.length && stack[stack.length - 1].kind === 'list';
  function flush() {
    if (!para) return;
    const text = para.lines.join(' ').trim();
    if (text || para.lead) {
      const cls = [para.item ? 'li-first' : 'p', para.cont ? 'cont' : ''].join(' ').trim();
      block(para.item ? 'div' : 'p', cls, para.a, para.b, (para.item || '') + (para.lead || '') + conv(text));
    }
    para = null;
  }
  function add(text, ln) {
    if (!para) { para = { lines: [], a: ln, b: ln, lead, cont, item: null }; lead = ''; cont = false; }
    para.lines.push(text);
    para.b = ln;
  }
  function itemLabel(st) {
    st.n++;
    if (st.type === 'itemize') return '';
    const roman = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x'];
    if (st.style === 'roman') return `<span class="lbl nosel">(${roman[st.n - 1]})</span> `;
    if (st.style === 'boldarabic') return `<span class="lbl nosel b">${st.n}.</span> `;
    return `<span class="lbl nosel">${st.n}.</span> `;
  }
  function readUntil(k, endRe) {         // collect lines k.. until endRe matches; returns {text, end}
    const buf = [];
    for (let j = k; j < stop; j++) {
      buf.push(strip(L[j]));
      if (endRe.test(L[j])) return { lines: buf, end: j };
    }
    problems.push('unterminated block at line ' + (k + 1));
    return { lines: buf, end: stop - 1 };
  }
  function secNum() { return appendix ? String.fromCharCode(64 + sec) : String(sec); }

  for (let k = start; k < stop; k++) {
    const ln = k + 1;
    const raw = strip(L[k]);
    const t = raw.trim();
    if (!t) { flush(); continue; }
    let m;
    if (t === '\\maketitle' || /^\\(needspace|setlength|setlist|renewcommand|FloatBarrier|medskip|smallskip|bigskip|noindent)\b/.test(t)) {
      if (t.startsWith('\\noindent')) { const rest = t.replace(/^\\noindent\s*/, ''); if (rest) add(rest, ln); }
      continue;
    }
    if (t === '\\appendix') { flush(); appendix = true; sec = 0; continue; }
    if ((m = t.match(/^\\(section|subsection)(\*?)\{/))) {
      flush();
      const lvl = m[1], star = m[2];
      let d = 0, e = m[0].length - 1;
      for (; e < t.length; e++) { if (t[e] === '{') d++; else if (t[e] === '}') { d--; if (d === 0) break; } }
      const ttl = t.slice(m[0].length, e);
      const lm = t.slice(e + 1).match(/\\label\{([^}]*)\}/);
      const key = lm ? lm[1] : null;
      let num = '';
      if (!star) {
        if (lvl === 'section') { sec++; sub = 0; num = secNum(); } else { sub++; num = secNum() + '.' + sub; }
      }
      if (key && labels[key] && labels[key].num !== num) problems.push(`section number ${num} != aux ${labels[key].num} for ${key}`);
      const inner = conv(ttl);
      curSec = (num ? num + ' ' : '') + inner.replace(/<span class="katex">[\s\S]*?<\/annotation>/g, (x) => { const a = x.match(/<annotation[^>]*>([\s\S]*?)<\/annotation>/); return a ? a[1] : ''; }).replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
      const tag = lvl === 'section' ? 'h2' : 'h3';
      if (key) emit(`<a class="anchor" id="${aid(key)}"></a>`);
      block(tag, 'hd', ln, ln, (num ? `<span class="secnum nosel">${num}</span> ` : '') + inner);
      continue;
    }
    if ((m = t.match(/^\\paragraph\{(.*?)\}\s*(.*)$/))) {
      flush();
      lead = `<span class="lead">${conv(m[1])}</span> `;
      if (m[2]) add(m[2], ln);
      continue;
    }
    if ((m = t.match(/^\\begin\{(itemize|enumerate)\}(\[(.*)\])?/))) {
      flush();
      const style = /roman/.test(m[3] || '') ? 'roman' : /textbf\{\\arabic/.test(m[3] || '') ? 'boldarabic' : 'arabic';
      stack.push({ kind: 'list', type: m[1], style, n: 0 });
      emit(m[1] === 'itemize' ? '<ul class="list">' : '<ol class="list">');
      continue;
    }
    if ((m = t.match(/^\\end\{(itemize|enumerate)\}/))) {
      flush();
      const st = stack.pop();
      if (st && st.n) emit('</li>');
      emit(m[1] === 'itemize' ? '</ul>' : '</ol>');
      continue;
    }
    if ((m = t.match(/^\\item\s*(.*)$/))) {
      flush();
      const st = stack[stack.length - 1];
      if (st.n) emit('</li>');
      const lbl = itemLabel(st);
      emit('<li>');
      para = { lines: [], a: ln, b: ln, lead: '', cont: false, item: lbl || ' ' };
      if (m[1]) { para.lines.push(m[1]); }
      continue;
    }
    if ((m = t.match(/^\\begin\{(lemma|proposition|corollary|definition|remark)\}(\[(.*?)\])?(\\label\{([^}]*)\})?/))) {
      flush();
      const [name, style] = THM[m[1]];
      let key = m[5];
      if (!key && /^\\label\{/.test((L[k + 1] || '').trim())) key = L[k + 1].trim().match(/\\label\{([^}]*)\}/)[1];
      const num = key && labels[key] ? labels[key].num : '??';
      stack.push({ kind: 'thm' });
      emit(`<div class="thm thm-${style}"${key ? ` id="${aid(key)}"` : ''}>`);
      lead = `<span class="thm-head">${name} ${num}</span>${m[3] ? ` <span class="thm-title">(${conv(m[3])})</span>` : ''}<span class="thm-head">.</span> `;
      const rest = t.replace(m[0], '').trim();
      if (rest) add(rest, ln);
      continue;
    }
    if ((m = t.match(/^\\end\{(lemma|proposition|corollary|definition|remark)\}/))) {
      flush();
      stack.pop();
      emit('</div>');
      continue;
    }
    if (t.startsWith('\\[') || /^\\begin\{(equation|gather\*|align\*)\}/.test(t)) {
      flush();
      const isEq = /^\\begin\{(equation|gather\*|align\*)\}/.exec(t);
      const endRe = isEq ? new RegExp('\\\\end\\{' + isEq[1].replace('*', '\\*') + '\\}') : /\\\]/;
      const r = readUntil(k, endRe);
      let txt = r.lines.join('\n');
      let after = '';
      let tag = null, key = null;
      if (isEq) {
        const envName = isEq[1];
        const inner = txt.slice(txt.indexOf('}') + 1, txt.lastIndexOf('\\end{'));
        after = txt.slice(txt.lastIndexOf('\\end{') + ('\\end{' + envName + '}').length);
        const lm = inner.match(/\\label\{([^}]*)\}/);
        if (lm) { key = lm[1]; tag = labels[key] ? labels[key].num : '??'; }
        const body_ = inner.replace(/\\label\{[^}]*\}/, '');
        txt = envName === 'equation' ? body_ : `\\begin{${envName === 'align*' ? 'aligned' : 'gathered'}}${body_}\\end{${envName === 'align*' ? 'aligned' : 'gathered'}}`;
      } else {
        const a = txt.indexOf('\\['), b = txt.lastIndexOf('\\]');
        after = txt.slice(b + 2);
        txt = txt.slice(a + 2, b);
      }
      block('div', 'math', ln, r.end + 1, math(txt, true, tag), key ? ` data-key="${key}"` : '');
      if (key) emit(`<a class="anchor" id="${aid(key)}"></a>`);
      k = r.end;
      if (after.trim()) add(after.trim(), r.end + 1); else cont = true;
      continue;
    }
    if (/^\\begin\{table\}/.test(t)) {
      flush();
      const r = readUntil(k, /\\end\{table\}/);
      tableBlock(k, r);
      k = r.end;
      continue;
    }
    if (/^\\begin\{thebibliography\}/.test(t)) {
      flush();
      const r = readUntil(k, /\\end\{thebibliography\}/);
      curSec = 'References';
      block('h2', 'hd', ln, ln, 'References');
      let cur = null;
      const out = () => { if (cur) { const txt = cur.lines.join(' '); const id = block('p', 'bib', cur.a, cur.b, `<span class="bib-lbl nosel">[${cur.lbl}]</span> ` + conv(txt)); body[body.length - 1] = body[body.length - 1].replace(`id="${id}"`, `id="${id}" data-bib="bib-${cur.key}"`); emit(`<a class="anchor" id="bib-${cur.key}"></a>`); } };
      for (let j = k + 1; j < r.end; j++) {
        const lj = strip(L[j]).trim();
        const bm = lj.match(/^\\bibitem\[([^\]]*)\]\{([^}]*)\}\s*(.*)$/);
        if (bm) { out(); cur = { lbl: bm[1], key: bm[2], lines: bm[3] ? [bm[3]] : [], a: j + 1, b: j + 1 }; continue; }
        if (cur && lj) { cur.lines.push(lj); cur.b = j + 1; }
      }
      out();
      k = r.end;
      continue;
    }
    if (/^\\end\{document\}/.test(t)) break;
    add(raw.trim(), ln);
  }
  flush();

  function tableBlock(k0, r) {
    const lines = r.lines;
    const caption = (() => { const j = lines.findIndex((l) => l.includes('\\caption{')); if (j < 0) return null; let txt = lines.slice(j).join(' '); const s0 = txt.indexOf('\\caption{') + 9; let d = 1, e = s0; for (; e < txt.length; e++) { if (txt[e] === '{') d++; else if (txt[e] === '}') { d--; if (d === 0) break; } } return { text: txt.slice(s0, e), line: k0 + j + 1 }; })();
    const lab = lines.join(' ').match(/\\label\{(tab:[^}]*)\}/);
    const key = lab ? lab[1] : null;
    const tb = lines.findIndex((l) => l.includes('\\begin{tabular}'));
    const te = lines.findIndex((l) => l.includes('\\end{tabular}'));
    emit(`<figure class="tbl"${key ? ` id="${aid(key)}"` : ''}><div class="tbl-wrap"><table>`);
    let buf = [], a = null, first = true, sep = false;
    for (let j = tb + 1; j < te; j++) {
      const ln = k0 + j + 1;
      let l = lines[j].trim();
      if (!l) continue;
      if (/^\\(toprule|bottomrule)/.test(l)) continue;
      if (/^\\midrule/.test(l)) { sep = true; continue; }
      if (/^\\cmidrule/.test(l)) continue;
      if (/^\\renewcommand|^\\setlength/.test(l)) continue;
      if (a === null) a = ln;
      buf.push(l);
      if (/\\\\\s*$/.test(l)) {
        const row = buf.join(' ').replace(/\\\\\s*$/, '');
        const cells = splitCells(row);
        const tag = first ? 'th' : 'td';
        const inner = cells.map((c) => {
          const mc = c.trim().match(/^\\multicolumn\{(\d+)\}\{[^}]*\}\{([\s\S]*)\}$/);
          return mc ? `<${tag} colspan="${mc[1]}">${conv(mc[2])}</${tag}>` : `<${tag}>${conv(c.trim())}</${tag}>`;
        }).join('');
        block('tr', (first ? 'thead' : '') + (sep && !first ? ' sep' : ''), a, ln, inner);
        first = false; sep = false; buf = []; a = null;
      }
    }
    emit('</table></div>');
    if (caption) {
      const n = key && labels[key] ? labels[key].num : '??';
      block('figcaption', 'cap', caption.line, caption.line, `<span class="cap-lbl">Table ${n}.</span> ` + conv(caption.text));
    }
    emit('</figure>');
  }
  function splitCells(row) {
    const cells = []; let d = 0, cur = '', inMath = false;
    for (let j = 0; j < row.length; j++) {
      const c = row[j];
      if (row.startsWith('\\(', j)) inMath = true;
      if (row.startsWith('\\)', j)) inMath = false;
      if (c === '{') d++; if (c === '}') d--;
      if (c === '&' && d === 0 && !inMath && row[j - 1] !== '\\') { cells.push(cur); cur = ''; continue; }
      cur += c;
    }
    cells.push(cur);
    return cells;
  }

  return { html: body.join('\n'), blocks, problems, lineCount: L.length };
}
