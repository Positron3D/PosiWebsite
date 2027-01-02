/* Positron color painter. Model: assets/models/positron-v3-2.json (built from the v3.2.2 CAD). */
(() => {
  const $ = id => document.getElementById(id);
  const KEY = 'positron-painter-2';
  const IDEAS = [
    ['Positron', '#17191C', '#DE9400'], ['Panda', '#1B1C1F', '#F2F1EC'], ['Purple Posi', '#5B2A9D', '#1B1C1F'], ['Teal and neon', '#12A79D', '#E4F51E'],
    ['Peacock', '#0F4C75', '#D98A4A'], ['Toxic waste', '#17191A', '#4BEB2C'], ['Villain', '#6A35B0', '#4BEB2C'], ['Navy and cream', '#12264A', '#F4F0DC'],
    ['Sunset', '#8A2BB0', '#FF8A2B'], ['Race day', '#F2F2EE', '#C4202B'], ['Vaporwave', '#FF6EC7', '#7DE3F4'], ['Stealth', '#1B1C1F', '#62666C']
  ].map(([n, c, a]) => ({ n, c, a }));
  let S = { ...pick(IDEAS[0]), o: {} }, hist = [], sel = -1, draw = () => {}, parts = [];
  function pick(i) { return { c: i.c, a: i.a }; }
  const clone = s => JSON.parse(JSON.stringify(s)), hex = v => /^#[0-9a-f]{6}$/i.test(v);

  /* state <-> link, e.g. #17191c-de9400-p0xff2d9b */
  const code = () => [S.c.slice(1), S.a.slice(1), ...Object.entries(S.o).map(([i, c]) => `p${i}x${c.slice(1)}`)].join('-').toLowerCase();
  function parse(t) {
    const p = String(t || '').replace(/^#/, '').split('-'), c = '#' + p[0], a = '#' + p[1]; if (!hex(c) || !hex(a)) return null;
    const o = {}; p.slice(2).forEach(x => { const m = /^p(\d{1,2})x([0-9a-f]{6})$/.exec(x); if (m) o[m[1]] = '#' + m[2]; });
    return { c, a, o };
  }
  try { S = parse(location.hash) || parse(localStorage.getItem(KEY)) || S; } catch (e) {}

  const LAB = ['Primary', 'Accent'];
  $('cols').innerHTML = LAB.map((n, i) => `<div class="painter__color"><input type="color" id="k${i}" aria-label="${n} color"><span>${n}</span><input type="text" id="h${i}" maxlength="7" spellcheck="false" aria-label="${n} hex code"></div>`).join('');
  $('ideas').innerHTML = IDEAS.map((d, i) => `<button data-i="${i}"><i><b style="background:${d.c}"></b><b style="background:${d.a}"></b></i>${d.n}</button>`).join('');
  const get = i => i ? S.a : S.c, put = (i, v) => { if (i) S.a = v; else S.c = v; };

  function show() {
    LAB.forEach((n, i) => { $('k' + i).value = get(i).toLowerCase(); if (document.activeElement !== $('h' + i)) $('h' + i).value = get(i).toUpperCase(); });
    document.querySelectorAll('#ideas button').forEach(b => { const d = IDEAS[b.dataset.i]; b.setAttribute('aria-pressed', (d.c + d.a).toLowerCase() === (S.c + S.a).toLowerCase()); });
    $('partbox').hidden = sel < 0;
    if (sel >= 0) { $('pname').textContent = parts[sel][0]; $('pcol').value = (S.o[sel] || (parts[sel][1] === 'P' ? S.c : S.a)).toLowerCase(); }
    try { localStorage.setItem(KEY, code()); } catch (e) {}
    draw();
  }
  const save = () => { hist.push(clone(S)); if (hist.length > 80) hist.shift(); };
  function wire(el, set) { let on = false; el.addEventListener('input', () => { if (!on) { save(); on = true; } set(el.value); show(); }); el.addEventListener('change', () => { on = false; }); }
  for (let i = 0; i < 2; i++) {
    wire($('k' + i), v => put(i, v)); const h = $('h' + i);
    h.addEventListener('input', () => { const v = '#' + h.value.trim().replace(/^#/, ''); if (hex(v)) { save(); put(i, v); show(); } }); h.addEventListener('blur', show);
  }
  wire($('pcol'), v => { S.o[sel] = v; });
  $('preset').onclick = () => { if (S.o[sel]) { save(); delete S.o[sel]; show(); } };
  $('pclose').onclick = () => { sel = -1; show(); };
  $('ideas').onclick = e => { const b = e.target.closest('button'); if (b) { save(); S = { ...pick(IDEAS[b.dataset.i]), o: {} }; sel = -1; show(); } };
  $('undo').onclick = () => { if (hist.length) { S = hist.pop(); show(); } else $('msg').textContent = 'Nothing to undo.'; };
  $('swap').onclick = () => { save(); [S.c, S.a] = [S.a, S.c]; show(); };
  const live = /(^|\.)positron3d\.com$/.test(location.hostname); if (live) $('copy').textContent = 'Copy Link';
  $('copy').onclick = async () => {
    const list = LAB.map((n, i) => `${n} ${get(i).toUpperCase()}`).concat(Object.entries(S.o).map(([i, c]) => `${parts[i]?.[0]} ${c.toUpperCase()}`)).join(', ');
    const t = live ? location.origin + location.pathname + '#' + code() : list;
    try { await navigator.clipboard.writeText(t); $('msg').textContent = 'Copied: ' + t; } catch (e) { $('msg').textContent = t; }
  };
  window.addEventListener('hashchange', () => { const p = parse(location.hash); if (p) { save(); S = p; show(); } });

  const VIEWS = [['Front', .42, 1.2], ['Left', -1.2, 1.25], ['Right', 1.25, 1.25], ['Back', 3.5, 1.15], ['Top', 0, .2]];
  $('views').innerHTML = VIEWS.map((v, i) => `<button data-i="${i}">${v[0]}</button>`).join('');
  let th = VIEWS[0][1], ph = VIEWS[0][2], R = 760, tx = 0, ty = 0;
  const canvas = $('view');

  async function load() {
    const r = await fetch('assets/models/positron-v3-2.json'); if (!r.ok) throw new Error('model ' + r.status);
    const D = await r.json(); parts = D.parts;
    const z = Uint8Array.from(atob(D.b), c => c.charCodeAt(0));
    const buf = await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
    const at = Math.ceil(D.nv * 6 / 4) * 4, q = new Uint16Array(buf, 0, D.nv * 3), idx = new Uint32Array(buf, at, D.nf * 3), g = new Uint8Array(buf, at + D.nf * 12, D.nf);
    const N = parts.length, solid = [], glass = [];
    for (let t = 0; t < D.nf; t++) (g[t] === N + 2 ? glass : solid).push(t);
    const geo = list => {
      const p = new Float32Array(list.length * 9), a = new Float32Array(list.length * 3);
      list.forEach((t, n) => { for (let j = 0; j < 3; j++) { const v = idx[t * 3 + j] * 3, o = n * 9 + j * 3; for (let k = 0; k < 3; k++) p[o + k] = D.lo[k] + q[v + k] * D.sc; a[n * 3 + j] = g[t]; } });
      const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.BufferAttribute(p, 3)); b.setAttribute('part', new THREE.BufferAttribute(a, 1)); return b;
    };
    const tex = new Uint8Array(64 * 4), map = new THREE.DataTexture(tex, 64, 1, THREE.RGBAFormat), role = new Uint8Array(64 * 4);
    parts.forEach((p, i) => { role[i * 4] = p[1] === 'A' ? 255 : 0; }); const rmap = new THREE.DataTexture(role, 64, 1, THREE.RGBAFormat); rmap.needsUpdate = true;
    const F = x => Number(x).toFixed(6), U = { pri: { value: new THREE.Vector3() }, acc: { value: new THREE.Vector3() }, sel: { value: -1 }, ov: { value: map }, ro: { value: rmap } };
    const mat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: U, extensions: { derivatives: true },
      vertexShader: 'attribute float part;varying highp vec3 e;varying float g;void main(){g=part;vec4 p=modelViewMatrix*vec4(position,1.);e=p.xyz;gl_Position=projectionMatrix*p;}',
      fragmentShader: `precision highp float;uniform vec3 pri,acc;uniform float sel;uniform sampler2D ov,ro;varying highp vec3 e;varying float g;
      void main(){vec3 k;float m=0.;
        if(g>${F(N + .5)})k=vec3(.03);else if(g>${F(N - .5)})k=vec3(.44);
        else{vec2 t=vec2((g+.5)/64.,.5);vec4 o=texture2D(ov,t);k=o.a>.5?pow(o.rgb,vec3(2.2)):texture2D(ro,t).r>.5?acc:pri;m=abs(g-sel)<.5?1.:0.;}
        vec3 n=normalize(cross(dFdx(e),dFdy(e)));if(dot(n,e)>0.)n=-n;vec3 L=normalize(vec3(-.45,.75,.6));
        float d=max(dot(n,L),0.)*.74+max(dot(n,normalize(vec3(.8,.15,.5))),0.)*.28+(.5+.5*n.y)*.2+.2;float s=pow(max(dot(n,normalize(L-normalize(e))),0.),34.)*.11;
        vec3 q=k*d+s+.012;q=mix(q,vec3(1.,.36,.01),m*.28*(1.-abs(normalize(e).z*n.z)));gl_FragColor=vec4(pow(q,vec3(1./2.2)),1.);}` });
    const sc = new THREE.Scene(), root = new THREE.Group(), body = new THREE.Mesh(geo(solid), mat);
    const pane = new THREE.Mesh(geo(glass), new THREE.MeshBasicMaterial({ color: 0xdfeef2, transparent: true, opacity: .2, side: THREE.DoubleSide, depthWrite: false }));
    const table = new THREE.Mesh(new THREE.CircleGeometry(430, 96), new THREE.MeshBasicMaterial({ color: 0x565e68 })); table.rotation.x = -Math.PI / 2; table.position.set(-190, 117.6, 225);
    root.add(body, pane, table); root.position.set(190, -225, -225); sc.add(root);
    const gl = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }), cam = new THREE.PerspectiveCamera(30, 1, 20, 5000); let due = 0;
    const rgb = (v, h) => { const x = parseInt(h.slice(1), 16); v.set(...[x >> 16, x >> 8 & 255, x & 255].map(n => Math.pow(n / 255, 2.2))); };
    draw = () => { if (due) return; due = requestAnimationFrame(() => {
      due = 0; rgb(U.pri.value, S.c); rgb(U.acc.value, S.a); U.sel.value = sel;
      tex.fill(0); Object.entries(S.o).forEach(([i, h]) => { const x = parseInt(h.slice(1), 16); tex.set([x >> 16, x >> 8 & 255, x & 255, 255], i * 4); }); map.needsUpdate = true;
      const w = $('stage').clientWidth, h = $('stage').clientHeight; gl.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); gl.setSize(w, h, false); cam.aspect = w / h;
      const d = R * Math.max(1, 1.35 / (w / h)); cam.position.set(d * Math.sin(ph) * Math.sin(th), d * Math.cos(ph), d * Math.sin(ph) * Math.cos(th)); cam.up.set(0, 1, 0); cam.lookAt(0, 0, 0); cam.translateX(tx); cam.translateY(ty); cam.updateProjectionMatrix(); gl.render(sc, cam);
    }); };
    new ResizeObserver(draw).observe($('stage')); $('hint').textContent = 'Drag to spin, scroll or pinch to zoom, tap a part to paint just that one.'; show();

    const pts = new Map(), ray = new THREE.Raycaster(); let gap = 0, moved = 0;
    canvas.addEventListener('pointerdown', e => { canvas.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); gap = 0; if (pts.size === 1) moved = 0; else moved = 99; });
    const up = e => {
      pts.delete(e.pointerId); gap = 0; if (e.type !== 'pointerup' || moved > 6) return;
      const b = canvas.getBoundingClientRect(); cam.updateMatrixWorld(); ray.setFromCamera({ x: (e.clientX - b.left) / b.width * 2 - 1, y: 1 - (e.clientY - b.top) / b.height * 2 }, cam);
      const hit = ray.intersectObject(body)[0], i = hit ? body.geometry.attributes.part.getX(hit.face.a) : 999; sel = i < N ? i : -1; show();
    };
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
    canvas.addEventListener('pointermove', e => {
      const o = pts.get(e.pointerId); if (!o) return; const dx = e.clientX - o[0], dy = e.clientY - o[1]; moved += Math.abs(dx) + Math.abs(dy); pts.set(e.pointerId, [e.clientX, e.clientY]);
      if (pts.size === 2) { const [a, b] = [...pts.values()], n = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) R = Math.min(1600, Math.max(160, R * gap / n)); gap = n; tx -= dx * R / 1800; ty += dy * R / 1800; }
      else if (e.shiftKey || e.buttons === 2) { tx -= dx * R / 1000; ty += dy * R / 1000; }
      else { th -= dx * .008; ph = Math.min(1.56, Math.max(.05, ph - dy * .008)); }
      draw();
    });
    canvas.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('wheel', e => { e.preventDefault(); R = Math.min(1600, Math.max(160, R * Math.exp(e.deltaY * .001))); draw(); }, { passive: false });
    $('views').onclick = e => { const b = e.target.closest('button'); if (!b) return; [, th, ph] = VIEWS[b.dataset.i]; R = 760; tx = ty = 0; draw(); };
  }
  show();
  load().catch(e => { $('hint').textContent = 'The 3D view could not start here. Try the latest Chrome, Edge, Firefox or Safari. (' + e.message + ')'; });
})();
