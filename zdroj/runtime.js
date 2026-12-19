/* Miniaturní běhové prostředí pro šablonu webu (sc-for, sc-if, {{…}}, onClick/onChange). */
var DC = (function () {
  function get(scope, path) {
    path = path.trim();
    if (path === 'true') return true; if (path === 'false') return false;
    var parts = path.split('.'), v = scope;
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  var ONE = /^\{\{([^}]+)\}\}$/, ANY = /\{\{([^}]+)\}\}/g;
  function str(v) { return v == null || v === false ? '' : String(v); }
  function walk(src, scope, parent) {
    src.childNodes.forEach(function (n) {
      if (n.nodeType === 3) { parent.appendChild(document.createTextNode(n.nodeValue.replace(ANY, function (_, p) { return str(get(scope, p)); }))); return; }
      if (n.nodeType !== 1) return;
      var tag = n.localName;
      if (tag === 'sc-for') {
        var m = (n.getAttribute('list') || '').match(ONE), list = m ? get(scope, m[1]) : null, as = n.getAttribute('as');
        (list || []).forEach(function (item, i) { var s = Object.create(scope); s[as] = item; s.index = i; walk(n, s, parent); });
        return;
      }
      if (tag === 'sc-if') {
        var m2 = (n.getAttribute('value') || '').match(ONE), v = m2 ? get(scope, m2[1]) : null;
        if (v) walk(n, scope, parent);
        return;
      }
      var el = n.namespaceURI === 'http://www.w3.org/2000/svg' ? document.createElementNS(n.namespaceURI, tag) : document.createElement(tag);
      for (var a = 0; a < n.attributes.length; a++) {
        var at = n.attributes[a], name = at.name, val = at.value, one = val.match(ONE);
        if (name.indexOf('hint-') === 0) continue;
        if (/^on[a-z]+$/.test(name) && one) {
          var fn = get(scope, one[1]);
          if (typeof fn === 'function') el.addEventListener(name === 'onchange' ? 'input' : name.slice(2), fn);
          continue;
        }
        if (one) {
          var v1 = get(scope, one[1]);
          if (v1 === false || v1 == null) continue;
          if (name === 'value') { el.value = str(v1); }
          el.setAttribute(name, v1 === true ? '' : String(v1));
        } else {
          el.setAttribute(name, val.replace(ANY, function (_, p) { return str(get(scope, p)); }));
        }
      }
      walk(n.namespaceURI === 'http://www.w3.org/2000/svg' || !n.content ? n : n.content, scope, el);
      parent.appendChild(el);
    });
  }
  function mount(Comp, tpl, root) {
    var inst;
    function render() {
      var act = document.activeElement, id = act && act.id, s0 = act && act.selectionStart, s1 = act && act.selectionEnd;
      var frag = document.createDocumentFragment();
      walk(tpl.content, inst.renderVals(), frag);
      root.replaceChildren(frag);
      if (id) { var e = document.getElementById(id); if (e) { e.focus(); try { e.setSelectionRange(s0, s1); } catch (x) {} } }
      if (inst._mounted) { if (inst.componentDidUpdate) inst.componentDidUpdate(); } else { inst._mounted = true; if (inst.componentDidMount) inst.componentDidMount(); }
    }
    window.DCLogic = window.DCLogic || null;
    inst = new Comp({});
    inst.setState = function (u) { Object.assign(inst.state, u); render(); };
    render();
    if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  }
  return { mount: mount };
})();
class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } }
