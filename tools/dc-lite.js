/* dc-lite: a small stand-alone runtime for the portfolio pages.
   It renders the <template id="dc-template"> markup with the page's
   Component class: {{holes}}, <sc-for>, <sc-if> and on* event props. */
(function () {
  'use strict';

  class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(patch) {
      this.state = Object.assign({}, this.state, typeof patch === 'function' ? patch(this.state) : patch);
      if (this.__render) this.__render();
    }
  }
  window.DCLogic = DCLogic;

  const HOLE = /\{\{\s*([^}]*?)\s*\}\}/g;
  const WHOLE = /^\s*\{\{\s*([^}]*?)\s*\}\}\s*$/;

  function lookup(scope, path) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    let v = scope;
    for (const part of path.split('.')) {
      if (v == null) return undefined;
      v = v[part];
    }
    return v;
  }
  function raw(str, scope) {
    const m = WHOLE.exec(str);
    return m ? lookup(scope, m[1]) : str;
  }
  function interp(str, scope) {
    return str.replace(HOLE, (_, p) => { const v = lookup(scope, p); return v == null ? '' : String(v); });
  }

  function renderChildren(src, scope, out) {
    for (const n of src.childNodes) renderNode(n, scope, out);
  }

  function renderNode(n, scope, out) {
    if (n.nodeType === 3) { out.appendChild(document.createTextNode(interp(n.nodeValue, scope))); return; }
    if (n.nodeType !== 1) return;
    const tag = n.localName;
    if (tag === 'sc-if') {
      if (raw(n.getAttribute('value') || '', scope)) renderChildren(n, scope, out);
      return;
    }
    if (tag === 'sc-for') {
      const list = raw(n.getAttribute('list') || '', scope) || [];
      const as = n.getAttribute('as') || 'item';
      list.forEach((item, i) => {
        const s = Object.create(scope);
        s[as] = item; s.index = i;
        renderChildren(n, s, out);
      });
      return;
    }
    const el = document.createElementNS(n.namespaceURI, n.localName);
    el.__dcEvents = {};
    for (const a of n.attributes) {
      const name = a.name;
      if (name.startsWith('hint-')) continue;
      if (/^on[a-z]+$/i.test(name)) {
        const fn = raw(a.value, scope);
        if (typeof fn === 'function') el.__dcEvents[name.slice(2).toLowerCase()] = fn;
        continue;
      }
      el.setAttribute(name, interp(a.value, scope));
    }
    renderChildren(n, scope, el);
    out.appendChild(el);
  }

  function bindEvents(el) {
    el.__dcBound = el.__dcBound || {};
    for (const type of Object.keys(el.__dcEvents || {})) {
      if (!el.__dcBound[type]) {
        el.__dcBound[type] = true;
        el.addEventListener(type, (e) => { const fn = el.__dcEvents[type]; if (fn) fn(e); });
      }
    }
  }

  function morph(live, next) {
    const a = Array.from(live.childNodes), b = Array.from(next.childNodes);
    for (let i = 0; i < b.length; i++) {
      const L = a[i], N = b[i];
      if (!L) { live.appendChild(N); if (N.nodeType === 1) bindTree(N); continue; }
      if (L.nodeType !== N.nodeType || L.nodeName !== N.nodeName) {
        live.replaceChild(N, L); if (N.nodeType === 1) bindTree(N); continue;
      }
      if (L.nodeType === 3) { if (L.nodeValue !== N.nodeValue) L.nodeValue = N.nodeValue; continue; }
      for (const at of Array.from(L.attributes)) if (!N.hasAttribute(at.name)) L.removeAttribute(at.name);
      for (const at of Array.from(N.attributes)) if (L.getAttribute(at.name) !== at.value) L.setAttribute(at.name, at.value);
      if (L.localName === 'input' && N.hasAttribute('value') && L.value !== N.getAttribute('value')) L.value = N.getAttribute('value');
      L.__dcEvents = N.__dcEvents; bindEvents(L);
      morph(L, N);
    }
    for (let i = a.length - 1; i >= b.length; i--) live.removeChild(a[i]);
  }
  function bindTree(el) {
    bindEvents(el);
    for (const c of el.children) bindTree(c);
  }

  function start() {
    const tpl = document.getElementById('dc-template');
    const script = document.querySelector('script[type="text/x-dc"]');
    const mount = document.getElementById('dc-root');
    if (!tpl || !mount) return;
    const decl = JSON.parse((script && script.getAttribute('data-props')) || '{}');
    const props = {};
    for (const k of Object.keys(decl)) if (!k.startsWith('$') && 'default' in decl[k]) props[k] = decl[k].default;
    let Component = DCLogic;
    if (script) Component = new Function('DCLogic', script.textContent + '\nreturn Component;')(DCLogic);
    const inst = new Component(props);
    inst.props = props;
    const render = () => {
      const vals = inst.renderVals ? inst.renderVals() : {};
      const frag = document.createElement('div');
      renderChildren(tpl.content, vals, frag);
      morph(mount, frag);
    };
    inst.__render = render;
    render();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
