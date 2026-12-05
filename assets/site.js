/* getyield.io demonstrations. Each one moves notice, clarify, the next step, and holds on its answer.
   The HTML is the finished answer; this script only rewinds and plays it when motion is allowed. */
(function () {
  'use strict';
  window.__yd = 1;
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var moving = root.classList.contains('moving') && !reduce.matches;

  // a figure moves only when something causes it, and counts to its value: up or down, never past it
  function runCount(n, delay) {
    var from = parseFloat(n.getAttribute('data-from')), to = parseFloat(n.getAttribute('data-count'));
    var dec = +(n.getAttribute('data-dec') || 0), t0 = null, dur = +(n.getAttribute('data-ms') || 700);
    if (isNaN(from) || isNaN(to)) return;
    var fmt = function (v) { return dec ? v.toFixed(dec) : String(Math.round(v)); };
    n.textContent = fmt(from);
    var tick = function (t) {
      if (t0 === null) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      n.textContent = fmt(from + (to - from) * e);
      if (p < 1) requestAnimationFrame(tick);
    };
    setTimeout(function () { requestAnimationFrame(tick); }, delay || 250);
  }
  function countUp(el, k) {
    [].forEach.call(el.querySelectorAll('[data-count]'), function (n) {
      var host = n.closest('[data-step]');
      if (host && +host.getAttribute('data-step') === k) runCount(n, +(n.getAttribute('data-delay') || 250));
    });
    [].forEach.call(el.querySelectorAll('[data-tally]'), function (n) {
      var host = n.closest('[data-step]');
      if (!host || +host.getAttribute('data-step') !== k) return;
      var v = n.getAttribute('data-tally').split(','), ms = n.getAttribute('data-tally-ms').split(',');
      n.textContent = v[0];
      v.forEach(function (x, i) { setTimeout(function () { if (+el.getAttribute('data-at') === k) n.textContent = x; }, +ms[i]); });
    });
  }

  // which parts of a demonstration are seen at a step: data-step=k from k on, data-upto=k until k
  function seen(e, k) {
    var a = e.getAttribute('data-step'), b = e.getAttribute('data-upto');
    return (a === null || k >= +a) && (b === null || k <= +b);
  }
  // SITE-34: nothing appears or disappears in one cut. What leaves fades first; what arrives follows in a short stagger,
  // the timeline's items a beat after their line has drawn; the character arrives with a small bounce.
  function stagger(el, prev, k) {
    if (!moving || prev === null || prev === k) return;
    var parts = [].slice.call(el.querySelectorAll('[data-step],[data-upto]'));
    var going = parts.filter(function (e) { return seen(e, prev) && !seen(e, k); });
    var coming = parts.filter(function (e) { return !seen(e, prev) && seen(e, k); });
    var base = going.length ? 60 : 30;
    going.forEach(function (e) { e.style.transitionDelay = '0ms'; });
    coming.forEach(function (e, i) {
      var d = base + Math.min(i, 6) * 70 + (e.classList.contains('st') && k > prev ? 200 : 0);
      e.style.transitionDelay = d + 'ms';
      if (e.classList.contains('fold') || e.classList.contains('cfold')) {
        e.classList.remove('pop'); void e.offsetWidth; e.classList.add('pop');
        e.style.setProperty('--popd', d + 'ms');
      }
    });
    clearTimeout(el.__st);
    el.__st = setTimeout(function () { parts.forEach(function (e) { e.style.transitionDelay = ''; }); }, 1400);
  }

  // SITE-44: every demonstration loops by itself while it is on screen. Its steps show as thin segments: the current one
  // fills as its step plays, the last holds long enough to read, then they clear and it starts again with a smooth
  // return. A tap on a segment goes to that step and holds there a while, then the loop carries on. The fill is the
  // clock: one composited animation per demonstration, paused when it leaves the screen or the tab is hidden, and while
  // keyboard focus is on its segments. Reduce Motion: nothing loops or fills; the last step shows, and the segments work.
  var TAP_HOLD = 7000, CLEAR = 450;
  function Timer(ms, fn) { this.left = ms; this.fn = fn; this.playState = 'paused'; this.play(); }
  Timer.prototype.play = function () {
    if (this.playState !== 'paused') return;
    var self = this; this.playState = 'running'; this.at = Date.now();
    this.t = setTimeout(function () { self.playState = 'finished'; self.fn(); }, Math.max(0, this.left));
  };
  Timer.prototype.pause = function () { if (this.playState !== 'running') return; clearTimeout(this.t); this.left -= Date.now() - this.at; this.playState = 'paused'; };
  Timer.prototype.cancel = function () { clearTimeout(this.t); this.playState = 'idle'; };
  var keyFocus = function (t) { try { return t.matches(':focus-visible'); } catch (e) { return false; } };

  function Demo(el) {
    this.el = el;
    this.n = +el.getAttribute('data-n');
    this.first = el.classList.contains('hero-demo') ? 1 : 0;
    this.durs = (el.getAttribute('data-durs') || '').split(',').map(Number);
    // the last step holds long enough to read it: 2 s, plus 140 ms a word of what that step brings, from 6 s to 14 s
    var n = this.n, words = [].filter.call(el.querySelectorAll('[data-step="' + n + '"]'), function (e) { return !e.parentElement.closest('[data-step="' + n + '"]'); })
      .map(function (e) { return e.textContent; }).join(' ').split(/\s+/).filter(Boolean).length;
    this.hold = +el.getAttribute('data-hold') || Math.min(14000, Math.max(6000, 2000 + 140 * words));
    this.segs = [].slice.call(el.querySelectorAll('[data-go]'));
    this.bars = this.segs.map(function (b) { return b.querySelector('.sbar b'); });
    this.clock = null; this.view = false; this.focus = false; this.started = false;
    var self = this;
    this.segs.forEach(function (b) {
      b.addEventListener('click', function () { self.jump(+b.getAttribute('data-go')); });
    });
    var row = this.segs.length ? this.segs[0].parentNode : null;
    if (row) {
      row.addEventListener('focusin', function (ev) { self.focus = keyFocus(ev.target); self.sync(); });
      row.addEventListener('focusout', function (ev) { if (!row.contains(ev.relatedTarget)) { self.focus = false; self.sync(); } });
    }
  }
  Demo.prototype.go = function (k) {
    var was = this.el.hasAttribute('data-fresh') ? (moving ? this.first : this.n) : +this.el.getAttribute('data-at');
    stagger(this.el, was, k);
    this.el.removeAttribute('data-fresh');
    this.el.setAttribute('data-at', String(k));
    this.segs.forEach(function (b) {
      if (+b.getAttribute('data-go') === k) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current');
    });
    if (moving) countUp(this.el, k);
  };
  // segments before step k are full, step k's at `cur`, the rest clear
  Demo.prototype.paint = function (k, cur) {
    this.bars.forEach(function (b, i) { if (b) b.style.transform = 'scaleX(' + (i + 1 < k ? 1 : i + 1 === k ? cur : 0) + ')'; });
  };
  Demo.prototype.live = function () { return moving && this.view && !document.hidden && !this.focus; };
  Demo.prototype.cancel = function () { if (this.clock) { var c = this.clock; this.clock = null; c.cancel(); } };
  Demo.prototype.dur = function (k) { return k >= this.n ? this.hold : (this.durs[k] || 1800); };
  // show step k and run its clock: the step's own segment fills over `ms` (after `delay`), then the next step
  Demo.prototype.from = function (k, ms, delay) {
    var self = this, bar = this.bars[k - 1], c;
    this.cancel();
    this.go(k); this.paint(k, 0);
    ms = ms || this.dur(k); delay = delay || 0;
    var done = function () {
      if (self.clock !== c) return;
      self.clock = null;
      if (bar) { bar.style.transform = 'scaleX(1)'; if (c.effect) c.cancel(); }
      if (k < self.n) self.from(k + 1); else self.from(self.first, 0, CLEAR); // the last is full: they clear, it starts again
    };
    if (bar && bar.animate) {
      c = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: ms, delay: delay, easing: 'linear', fill: 'forwards' });
      c.onfinish = done;
    } else c = new Timer(ms + delay, done);
    this.clock = c;
    if (!this.live()) c.pause();
  };
  Demo.prototype.sync = function () {
    if (!moving) return;
    if (this.live()) {
      if (!this.started) { this.started = true; this.from(+this.el.getAttribute('data-at') || this.first); return; }
      if (this.clock && this.clock.playState === 'paused') this.clock.play();
    } else if (this.clock && this.clock.playState === 'running') this.clock.pause();
  };
  // a tap goes to that step and holds there a while; with Reduce Motion it just goes there
  Demo.prototype.jump = function (k) {
    this.started = true;
    if (!moving) { this.cancel(); this.go(k); this.paint(k, 1); return; }
    this.from(k, Math.max(TAP_HOLD, this.dur(k)));
  };
  Demo.prototype.still = function () { this.cancel(); this.go(this.n); this.paint(this.n, 1); };

  // each chapter's object holds its stage until the answer arrives (ORC-62 fix 1); on a phone it sits right under the
  // timeline's visible steps, with the character and the step buttons right under it (SITE-36). Transforms only.
  var offsetIn = function (e, anc) { var y = 0; while (e && e !== anc) { y += e.offsetTop; e = e.offsetParent; } return y; };
  var fitAll = function () {
    [].forEach.call(document.querySelectorAll('.cstage'), function (st) {
      var o = st.querySelector('.obj'); if (!o) return;
      var demo = st.closest('.demo'), sec = st.closest('section'), rail = demo.querySelector('.rail'), ctrl = demo.querySelector('.ctrl');
      var W = st.clientWidth, H = st.clientHeight, w = o.offsetWidth, h = o.offsetHeight;
      var km = +st.getAttribute('data-kmax') || 1.4;
      var phone = window.innerWidth < 900;
      var k = Math.max(1, Math.min(km, W / w, phone ? 9 : (H * 0.8) / h));
      st.style.setProperty('--k', k.toFixed(3));
      st.style.setProperty('--tx', Math.round((W - w * k) / 2 - o.offsetLeft) + 'px');
      var objTop = offsetIn(o, sec), cf = st.querySelector('.cfold');
      [1, 2].forEach(function (step) {
        var ty, fy, cy = 0;
        if (phone && rail) {
          var bottom = 0;
          [].forEach.call(rail.children, function (li) {
            var a = li.getAttribute('data-step');
            if (a === null || +a <= step) bottom = Math.max(bottom, offsetIn(li, sec) + li.offsetHeight);
          });
          ty = Math.round(bottom + 14 - objTop);
          if (ctrl) cy = Math.round((objTop + ty + h * k + 40) - offsetIn(ctrl, sec));
        } else {
          var c = H * 0.44;
          ty = Math.round(c - (h * k) / 2 - o.offsetTop);
        }
        // SITE-41: the character stands at the card's lower right edge, as in the hero and the close
        var fw = cf ? cf.offsetWidth : 84, fh = cf ? cf.offsetHeight : 105;
        var objRight = o.offsetLeft + (+st.style.getPropertyValue('--tx').replace('px', '') || 0) + w * k, objBottom = o.offsetTop + ty + h * k, fx;
        if (st.getAttribute('data-fold') === 'corner') {
          // on the card's lower right edge, its feet at the card's foot (the card's corner carries no figure)
          fx = Math.min(W - fw, objRight - fw * 0.55); fy = objBottom - fh * 0.86;
        } else if (W - objRight >= fw * 0.8) {
          // beside the object, outside it, so it never covers a figure
          fx = Math.min(W - fw, objRight + 6); fy = objBottom - fh;
        } else {
          // no room beside it: just under it, at the right
          fx = W - fw; fy = objBottom + 2;
          if (phone && ctrl) cy = Math.round((objTop + ty + h * k + fh + 10) - offsetIn(ctrl, sec));
        }
        fx = Math.round(Math.max(0, fx)); fy = Math.round(fy);
        st.style.setProperty('--fx' + step, fx + 'px');
        st.style.setProperty('--ty' + step, ty + 'px');
        st.style.setProperty('--fy' + step, fy + 'px');
        if (ctrl) ctrl.style.setProperty('--cy' + step, Math.min(0, cy) + 'px');
      });
    });
  };
  fitAll();
  var fitT; window.addEventListener('resize', function () { clearTimeout(fitT); fitT = setTimeout(fitAll, 150); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);

  var demos = {};
  [].forEach.call(document.querySelectorAll('.demo'), function (el) {
    var d = new Demo(el);
    demos[el.id || el.closest('section').id] = d;
    if (moving) { d.go(d.first); d.paint(d.first, 0); } else d.still();
  });

  // SITE-44: a demonstration plays only while it is on screen and the tab is shown; it picks up where it stopped. What is
  // on screen is read when the page scrolls or resizes, not by an IntersectionObserver: while an observer is watching,
  // Chrome restyles the page on every frame of every animation, the fill's included, which a loop would pay for all along.
  var watch = [], seenT = 0;
  var look = function () {
    seenT = 0;
    var vh = window.innerHeight;
    watch = watch.filter(function (w) {
      var r = w.el.getBoundingClientRect(), vis = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      return w.fn(vis, r.height, vh) !== false;
    });
  };
  var lookSoon = function () { if (!seenT) seenT = requestAnimationFrame(look); };
  if (moving) {
    Object.keys(demos).forEach(function (k) {
      var d = demos[k];
      watch.push({ el: d.el, fn: function (vis, h, vh) { var v = vis >= h * 0.25 || vis >= vh * 0.5; if (v !== d.view) { d.view = v; d.sync(); } } });
    });
    window.addEventListener('scroll', lookSoon, { passive: true });
    window.addEventListener('resize', lookSoon);
  }
  document.addEventListener('visibilitychange', function () { Object.keys(demos).forEach(function (k) { demos[k].sync(); }); });

  // the chooser opens its demonstration and plays it from the start
  [].forEach.call(document.querySelectorAll('[data-open]'), function (a) {
    a.addEventListener('click', function () {
      var d = demos[a.getAttribute('data-open')];
      if (!d) return;
      var sec = d.el.closest('section');
      var h = sec && sec.querySelector('h2');
      if (moving) { d.cancel(); d.go(d.first); d.paint(d.first, 0); d.started = true; }
      setTimeout(function () {
        if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
        if (moving) d.from(d.first);
      }, moving ? 650 : 0);
    });
  });

  // if Reduce Motion is switched on while the page is open, every loop stops on its answer
  var onReduce = function () {
    if (!reduce.matches) return;
    moving = false;
    root.classList.remove('moving');
    Object.keys(demos).forEach(function (k) { demos[k].still(); });
  };
  if (reduce.addEventListener) reduce.addEventListener('change', onReduce);

  // the character wakes the first time it comes into view: its ears settle to its mood, and it blinks (SITE-35)
  if (moving) {
    [].forEach.call(document.querySelectorAll('svg.mascot'), function (m) {
      watch.push({ el: m, fn: function (vis, h) { if (h && vis >= h * 0.6) { m.classList.add('awake'); return false; } } });
    });
    look();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(lookSoon);
  }

  // the card answers the pointer on a desk, and the scroll on a phone: a few degrees, nothing more
  if (moving) {
    var scenes = [].slice.call(document.querySelectorAll('.scene'));
    var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    var raf = 0;
    if (fine) {
      document.addEventListener('pointermove', function (ev) {
        if (raf) return;
        raf = requestAnimationFrame(function () {
          raf = 0;
          scenes.forEach(function (sc) {
            var r = sc.getBoundingClientRect();
            if (r.bottom < 0 || r.top > innerHeight) return;
            var x = Math.max(-1, Math.min(1, (ev.clientX - (r.left + r.width / 2)) / (r.width * 1.5)));
            var y = Math.max(-1, Math.min(1, (ev.clientY - (r.top + r.height / 2)) / (r.height * 2.5)));
            sc.style.setProperty('--tilty', (x * 5).toFixed(2) + 'deg');
            sc.style.setProperty('--tiltx', (-y * 4).toFixed(2) + 'deg');
          });
        });
      }, { passive: true });
    } else {
      window.addEventListener('scroll', function () {
        if (raf) return;
        raf = requestAnimationFrame(function () {
          raf = 0;
          scenes.forEach(function (sc) {
            var r = sc.getBoundingClientRect();
            if (r.bottom < 0 || r.top > innerHeight) return;
            var p = ((r.top + r.height / 2) / innerHeight) - 0.5;
            sc.style.setProperty('--tiltx', (p * 8).toFixed(2) + 'deg');
          });
        });
      }, { passive: true });
    }
  }

  // which card: the visitor picks what they are buying; the better card steps forward
  var WC = {
    groceries: { what: 'Groceries, $100', best: 'every', every: '3%', travel: '1%', ans: 'Use your <b>everyday card</b>.', line: '$3.00 per $100 as a statement credit. Your travel card gives $1.00.', miss: 'In November, 4 grocery purchases went on your travel card. Missed rewards: $5.20.' },
    dining: { what: 'Dining, $100', best: 'travel', every: '2%', travel: '3%', ans: 'Use your <b>travel card</b>.', line: '$3.00 per $100 as a statement credit. Your everyday card gives $2.00.', miss: 'In November, 6 dinners went on your everyday card. Missed rewards: $3.10.' },
    travel: { what: 'Travel, $100', best: 'travel', every: '1%', travel: '3%', ans: 'Use your <b>travel card</b>.', line: '$3.00 per $100 as a statement credit. Your everyday card gives $1.00.', miss: 'In November, 1 flight went on your everyday card. Missed rewards: $8.40.' }
  };
  var wc = document.getElementById('which-card-demo');
  if (wc) {
    [].forEach.call(wc.querySelectorAll('[data-cat]'), function (b) {
      b.addEventListener('click', function () {
        var c = WC[b.getAttribute('data-cat')];
        [].forEach.call(wc.querySelectorAll('[data-cat]'), function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        var swap = function () {
          wc.querySelector('[data-wc="what"]').textContent = c.what;
          wc.querySelector('[data-wc="every"]').textContent = c.every;
          wc.querySelector('[data-wc="travel"]').textContent = c.travel;
          wc.querySelector('[data-wc="ans"]').innerHTML = c.ans;
          wc.querySelector('[data-wc="line"]').textContent = c.line;
          wc.querySelector('[data-wc="miss"]').textContent = c.miss;
          wc.classList.remove('swapping');
        };
        if (moving) { wc.classList.add('swapping'); setTimeout(swap, 180); } else swap();
        [].forEach.call(wc.querySelectorAll('.wcard'), function (w) { w.classList.toggle('is-best', w.classList.contains(c.best)); });
        var d = demos['which-card-demo'];
        if (d) d.jump(d.n); // a category shows its answer and holds there a while, like a tap on a segment
      });
    });
  }

  // the sample message really copies, and says so
  [].forEach.call(document.querySelectorAll('[data-copy]'), function (b) {
    var box = b.closest('.msg'), src = box && box.querySelector('[data-copy-src]'), out = box && box.querySelector('.copied');
    b.addEventListener('click', function () {
      var text = src ? src.textContent : '';
      var done = function () { if (out) { out.textContent = 'Copied.'; setTimeout(function () { out.textContent = ''; }, 2500); } };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { fallback(); });
      else fallback();
      function fallback() {
        var r = document.createRange(); r.selectNodeContents(src); var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
        try { document.execCommand('copy'); done(); } catch (e) { if (out) out.textContent = 'Selected. Copy it from here.'; }
      }
    });
  });

  // Notify me: only when the switch is on and the mailing service's form address is set
  var form = document.querySelector('[data-notify-form]');
  if (form && root.getAttribute('data-notify') === 'on' && form.getAttribute('action')) {
    var out = form.querySelector('.result');
    form.addEventListener('submit', function (ev) {
      var email = form.querySelector('input[type=email]');
      if (!email.value || !email.checkValidity()) { ev.preventDefault(); out.textContent = 'Type an email address, then Notify me.'; email.focus(); return; }
      if (!window.fetch) return;
      ev.preventDefault();
      out.textContent = 'Sending.';
      fetch(form.getAttribute('action'), { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'email=' + encodeURIComponent(email.value) })
        .then(function (r) { return r.json().catch(function () { return { success: r.ok }; }); })
        .then(function (j) {
          if (j && j.success) { out.textContent = 'Done. One email, the day Yield is in the App Store.'; form.reset(); }
          else { out.textContent = 'Couldn’t send it. Nothing changed. Try again.'; }
        })
        .catch(function () { form.submit(); });
    });
  }

  // will it work with my cards: the app's own list (assets/cards.json, built by docs/site-redesign/tools/cards_from_app.py)
  var cards = document.getElementById('cards');
  if (cards) {
    var input = cards.querySelector('input'), list = cards.querySelector('ul'), miss = cards.querySelector('.miss'), data = null;
    var show = function () {
      if (!data) return;
      var q = input.value.trim(), ql = q.toLowerCase();
      list.innerHTML = '';
      if (ql.length < 2) { miss.hidden = true; return; }
      var hits = data.cards.filter(function (c) { return (c.name + ' ' + c.issuer + ' ' + (c.key || '')).toLowerCase().indexOf(ql) !== -1; }).slice(0, 8);
      hits.forEach(function (c) {
        var li = document.createElement('li');
        var b = document.createElement('b'); b.textContent = c.name;
        var t = document.createElement('span'); t.textContent = c.issuer + '. ' + c.note + '.';
        li.appendChild(b); li.appendChild(t); list.appendChild(li);
      });
      miss.hidden = hits.length > 0;
      if (!hits.length) miss.textContent = 'No card matches \u201c' + q + '\u201d yet. Coverage grows issuer by issuer, depth first.';
    };
    input.addEventListener('input', show);
    var load = function () {
      if (data) return;
      fetch('/assets/cards.json').then(function (r) { return r.json(); }).then(function (j) { data = j; show(); }).catch(function () {});
    };
    input.addEventListener('focus', load);
    if ('requestIdleCallback' in window) requestIdleCallback(load, { timeout: 4000 }); else setTimeout(load, 2000);
  }

})();
