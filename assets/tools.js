// Headshot cropper (canvas, local only) and headshot checklist.
(function () {
  var c = document.querySelector('[data-cropper]');
  if (c) {
    var cv = c.querySelector('[data-canvas]'), ctx = cv.getContext('2d'), fmt = c.querySelector('[data-fmt]');
    var zoomEl = c.querySelector('[data-zoom]'), dl = c.querySelector('[data-dl]'), empty = c.querySelector('[data-empty]');
    var stage = c.querySelector('[data-stage]');
    var img = null, z = 1, ox = 0, oy = 0, name = 'headshot';
    function opt() { return fmt.options[fmt.selectedIndex]; }
    function size() { var o = opt(), w = +o.dataset.w, h = +o.dataset.h, W = 800, H = Math.round(W * h / w); return [W, H]; }
    function base() { var s = size(); return Math.max(s[0] / img.width, s[1] / img.height); }
    function clamp() {
      var s = size(), k = base() * z, iw = img.width * k, ih = img.height * k;
      ox = Math.min(0, Math.max(s[0] - iw, ox)); oy = Math.min(0, Math.max(s[1] - ih, oy));
    }
    function draw(guides) {
      var s = size(); cv.width = s[0]; cv.height = s[1];
      ctx.fillStyle = '#0f172a'; ctx.fillRect(0, 0, s[0], s[1]);
      if (!img) return;
      clamp(); var k = base() * z;
      ctx.drawImage(img, ox, oy, img.width * k, img.height * k);
      if (guides !== false) {
        ctx.strokeStyle = 'rgba(255,255,255,.75)'; ctx.setLineDash([10, 8]); ctx.lineWidth = 2;
        [0.33, 0.8].forEach(function (f) { ctx.beginPath(); ctx.moveTo(0, s[1] * f); ctx.lineTo(s[0], s[1] * f); ctx.stroke(); });
        if (opt().value === 'square') { ctx.beginPath(); ctx.arc(s[0] / 2, s[1] / 2, s[0] / 2 - 2, 0, Math.PI * 2); ctx.stroke(); }
        ctx.setLineDash([]);
      }
    }
    function center() { var s = size(), k = base() * z; ox = (s[0] - img.width * k) / 2; oy = (s[1] - img.height * k) / 2 * 0.6; }
    c.querySelector('[data-file]').addEventListener('change', function (e) {
      var f = e.target.files[0]; if (!f) return;
      name = f.name.replace(/\.[^.]+$/, '') || 'headshot';
      var url = URL.createObjectURL(f), im = new Image();
      im.onload = function () { img = im; z = 1; zoomEl.value = 1; center(); empty.hidden = true; dl.disabled = false; draw(); };
      im.src = url;
    });
    fmt.addEventListener('change', function () { if (img) { center(); } draw(); });
    zoomEl.addEventListener('input', function () {
      if (!img) return; var s = size(), cx = s[0] / 2, cy = s[1] / 2, k0 = base() * z;
      var nz = +zoomEl.value, k1 = base() * nz;
      ox = cx - (cx - ox) * k1 / k0; oy = cy - (cy - oy) * k1 / k0; z = nz; draw();
    });
    var drag = null;
    stage.addEventListener('pointerdown', function (e) { if (!img) return; drag = [e.clientX, e.clientY, ox, oy]; stage.setPointerCapture(e.pointerId); });
    stage.addEventListener('pointermove', function (e) {
      if (!drag) return; var r = cv.width / cv.getBoundingClientRect().width;
      ox = drag[2] + (e.clientX - drag[0]) * r; oy = drag[3] + (e.clientY - drag[1]) * r; draw();
    });
    ['pointerup', 'pointercancel'].forEach(function (ev) { stage.addEventListener(ev, function () { drag = null; }); });
    dl.addEventListener('click', function () {
      if (!img) return; var o = opt(), W = +o.dataset.ow, H = +o.dataset.oh, s = size(), out = document.createElement('canvas');
      out.width = W; out.height = H; var k = base() * z * W / s[0], x = out.getContext('2d');
      x.imageSmoothingQuality = 'high'; x.drawImage(img, ox * W / s[0], oy * W / s[0], img.width * k, img.height * k);
      out.toBlob(function (b) {
        var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name + '-' + o.value + '.jpg'; a.click();
      }, 'image/jpeg', 0.92);
    });
    draw();
  }

  var k = document.querySelector('[data-check]');
  if (k) {
    var d = JSON.parse(k.querySelector('.chk-data').textContent), out = k.querySelector('[data-out]');
    var esc = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    k.querySelector('[data-go]').addEventListener('click', function () {
      var score = 0, miss = [];
      Object.keys(d.tips).forEach(function (q) {
        var r = k.querySelector('input[name="' + q + '"]:checked');
        if (r && r.value === '1') score++; else miss.push(d.tips[q]);
      });
      var lv = d.levels.filter(function (l) { return score >= l[0]; })[0];
      out.hidden = false;
      out.innerHTML = '<div>' + esc(d.result) + '</div><div class="score">' + score + '/' + d.n + '</div><div class="lvl" style="margin-top:6px">' +
        esc(lv[1]) + '</div><p style="margin-top:6px">' + esc(lv[2]) + '</p>' +
        (miss.length ? '<ul>' + miss.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' : '');
      out.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }
})();
