// London Medical Exchange — small site behaviours (no dependencies)

// Mobile menu
document.querySelectorAll('.nav-toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var nav = document.getElementById(btn.getAttribute('aria-controls'));
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
});

// Pre-select the programme in the enquiry form from ?course=slug
(function () {
  var params = new URLSearchParams(location.search);
  var course = params.get('course');
  var who = params.get('type');
  if (course) {
    var sel = document.querySelector('select[name="interest"]');
    if (sel) {
      for (var i = 0; i < sel.options.length; i++) {
        if (sel.options[i].value === course) sel.selectedIndex = i;
      }
    }
  }
  if (who) {
    var radio = document.querySelector('input[name="enquirer"][value="' + who + '"]');
    if (radio) radio.checked = true;
  }
})();

// Enquiry forms.
// If the form has a data-endpoint (e.g. a form service or your own server),
// the enquiry is POSTed there. Until one is set, the form opens the visitor's
// email app with the enquiry filled in, so no enquiry is lost.
// Form messages in the page's language (the Chinese, Japanese and Arabic pages are made by i18n.py).
var MSG = {
  en: { sending: 'Sending…', thanks: 'Thank you. We have received your enquiry and will reply within two working days.',
        error: 'Sorry, something went wrong. Please email us at ', mail: 'Your email app should now open with your enquiry ready to send.' },
  zh: { sending: '正在发送…', thanks: '谢谢！我们已收到您的咨询，将在两个工作日内回复。',
        error: '抱歉，发送失败。请发送电子邮件至 ', mail: '您的邮件应用即将打开，咨询内容已填好，可直接发送。' },
  ja: { sending: '送信中…', thanks: 'ありがとうございます。お問い合わせを受け付けました。2営業日以内にご返信いたします。',
        error: '申し訳ありません。送信できませんでした。次のアドレスまでメールでご連絡ください：', mail: 'メールアプリが開き、お問い合わせ内容が入力された状態になります。そのまま送信してください。' },
  ar: { sending: 'جارٍ الإرسال…', thanks: 'شكرًا لك. لقد استلمنا استفسارك وسنرد عليك خلال يومي عمل.',
        error: 'عذرًا، حدث خطأ ما. يرجى مراسلتنا عبر البريد الإلكتروني على ', mail: 'سيفتح تطبيق البريد الإلكتروني الآن وفيه استفسارك جاهز للإرسال.' }
}[(document.documentElement.lang || 'en').slice(0, 2)] || null;
if (!MSG) MSG = { sending: 'Sending…', thanks: 'Thank you. We have received your enquiry and will reply within two working days.', error: 'Sorry, something went wrong. Please email us at ', mail: 'Your email app should now open with your enquiry ready to send.' };
document.querySelectorAll('form.enquiry').forEach(function (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var status = form.querySelector('.form-status');
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var data = new FormData(form);
    var endpoint = form.getAttribute('data-endpoint');

    if (endpoint) {
      status.textContent = MSG.sending;
      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error();
          form.reset();
          status.textContent = MSG.thanks;
        })
        .catch(function () {
          status.textContent = MSG.error + form.getAttribute('data-email');
        });
      return;
    }

    var lines = [];
    data.forEach(function (value, key) {
      if (key === 'consent' || key === 'website') return;
      var field = form.querySelector('[name="' + key + '"]');
      var label = field && field.labels && field.labels[0] ? field.labels[0].textContent.replace('*', '').trim() : key;
      if (field && field.type === 'radio') label = 'I am';
      if (field && field.tagName === 'SELECT') value = field.options[field.selectedIndex].text;
      lines.push(label + ': ' + value);
    });
    var interestSel = form.querySelector('select[name="interest"]');
    var lang = document.documentElement.lang || 'en';
    var subject = 'Website enquiry' + (lang.indexOf('en') === 0 ? '' : ' [' + lang + ']') + (interestSel && interestSel.value ? ': ' + interestSel.options[interestSel.selectedIndex].text : '');
    location.href = 'mailto:' + form.getAttribute('data-email') +
      '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(lines.join('\n'));
    status.textContent = MSG.mail;
  });
});

// Header: solid background once the page is scrolled
(function () {
  var h = document.querySelector('.site-header');
  if (!h) return;
  function update() { h.classList.toggle('scrolled', window.scrollY > 30); }
  update();
  window.addEventListener('scroll', update, { passive: true });
})();

// "How can we help?" finder on the home page: go to the chosen page
document.querySelectorAll('form.finder').forEach(function (f) {
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = f.querySelector('select').value;
    if (v) location.href = v;
  });
});

// Drop-down menus: click to open; hover also opens on desktop
(function () {
  var menus = document.querySelectorAll('.menu');
  var hoverable = window.matchMedia('(hover: hover) and (min-width: 1021px)');
  function close(except) {
    menus.forEach(function (m) {
      if (m === except) return;
      m.classList.remove('open');
      m.querySelector('button').setAttribute('aria-expanded', 'false');
    });
  }
  menus.forEach(function (m) {
    var b = m.querySelector('button');
    var timer;
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !m.classList.contains('open');
      close(m);
      m.classList.toggle('open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    m.addEventListener('mouseenter', function () {
      if (!hoverable.matches) return;
      clearTimeout(timer); close(m); m.classList.add('open'); b.setAttribute('aria-expanded', 'true');
    });
    m.addEventListener('mouseleave', function () {
      if (!hoverable.matches) return;
      timer = setTimeout(function () { m.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); }, 150);
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.menu')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();

// Home page photo carousel: the photo in the middle is largest, its neighbours smaller and paler.
// Moved by dragging, the buttons underneath or the arrow keys; it loops round.
(function () {
  var stage = document.querySelector('.fc-stage');
  if (!stage) return;
  var items = [].slice.call(stage.querySelectorAll('.fc-item'));
  var n = items.length, pos = 0, target = 0, gap = 0, raf = 0, ease = 0.09;
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function size() { gap = items[0].offsetWidth * 0.98; draw(); }
  function draw() {
    items.forEach(function (it, i) {
      var d = ((i - pos) % n + n) % n;            // distance from the middle, wrapped to -n/2 .. n/2
      if (d > n / 2) d -= n;
      var a = Math.abs(d);
      var scale = Math.max(0.6, 1 - 0.2 * a);
      it.style.transform = 'translateX(' + (d * gap) + 'px) scale(' + scale.toFixed(3) + ')';
      it.style.opacity = a > 2.4 ? 0 : (a <= 1 ? 1 - 0.45 * a : 0.55 - 0.3 * (a - 1)).toFixed(3);
      it.style.zIndex = 100 - Math.round(a * 10);
      it.style.visibility = a > 2.5 ? 'hidden' : 'visible';
      it.classList.toggle('near', a < 1.5);       // the middle photo and its two neighbours
    });
  }
  function tick() {
    var d = target - pos;
    if (still || Math.abs(d) < 0.002) { pos = target; draw(); raf = 0; return; }
    pos += d * ease; draw(); raf = requestAnimationFrame(tick);
  }
  function go(t, e) { ease = e || 0.09; target = t; if (!raf) raf = requestAnimationFrame(tick); }

  stage.classList.add('ready');
  size();
  window.addEventListener('resize', size);

  // Drag: moving the pointer right moves the photos to the right
  var down = false, startX = 0, startT = 0;
  stage.addEventListener('pointerdown', function (e) {
    down = true; startX = e.clientX; startT = target;
    stage.setPointerCapture(e.pointerId); stage.classList.add('dragging');
  });
  stage.addEventListener('pointermove', function (e) {
    if (down) go(startT - (e.clientX - startX) / gap);
  });
  function up(e) {
    if (!down) return;
    down = false; stage.classList.remove('dragging');
    // A click without dragging on a side photo brings that photo to the middle
    if (e && e.type === 'pointerup' && Math.abs(e.clientX - startX) < 6) {
      var hit = document.elementFromPoint(e.clientX, e.clientY);
      var it = hit && hit.closest ? hit.closest('.fc-item') : null;
      if (it) {
        var d = ((items.indexOf(it) - Math.round(target)) % n + n) % n;
        if (d > n / 2) d -= n;
        go(Math.round(target) + d);
        return;
      }
    }
    go(Math.round(target));
  }
  stage.addEventListener('pointerup', up);
  stage.addEventListener('pointercancel', up);

  // Buttons: > moves the photos to the right, < to the left
  document.querySelectorAll('.fc-nav [data-dir]').forEach(function (b) {
    b.addEventListener('click', function () { go(Math.round(target) - +b.getAttribute('data-dir')); });
  });
  stage.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { e.preventDefault(); go(Math.round(target) - 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(Math.round(target) + 1); }
  });

  // Automatic turn: one photo every 1.8 seconds. It only waits while the photos are being dragged.
  // The dots between the arrows pause it, and a click anywhere else on the page starts it again.
  var dots = document.querySelector('.fc-dots'), paused = still;
  function sync() { if (dots) { dots.setAttribute('aria-pressed', paused ? 'true' : 'false'); dots.classList.toggle('paused', paused); } }
  setInterval(function () {
    if (!paused && !down && !document.hidden) go(Math.round(target) + 1, 0.12);
  }, 1800);
  if (dots) dots.addEventListener('click', function () { paused = !paused; sync(); });
  document.addEventListener('click', function (e) { if (paused && !still && dots && !dots.contains(e.target)) { paused = false; sync(); } });
  sync();
})();

// Services cards: give the text above "What we do" the same height across each row,
// so the bars line up and opening one card never moves its neighbours.
(function () {
  var cards = [].slice.call(document.querySelectorAll('.svc-card'));
  if (!cards.length) return;
  function level() {
    var tops = cards.map(function (c) { var t = c.querySelector('.svc-top'); t.style.minHeight = ''; return t; });
    var rows = {};
    cards.forEach(function (c, i) { var y = c.offsetTop; (rows[y] = rows[y] || []).push(tops[i]); });
    Object.keys(rows).forEach(function (y) {
      var r = rows[y]; if (r.length < 2) return;
      var h = Math.max.apply(null, r.map(function (t) { return t.offsetHeight; }));
      r.forEach(function (t) { t.style.minHeight = h + 'px'; });
    });
  }
  level();
  window.addEventListener('load', level);
  var timer; window.addEventListener('resize', function () { clearTimeout(timer); timer = setTimeout(level, 120); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(level);
})();

// Services side menu: mark the section currently on screen.
(function () {
  var links = [].slice.call(document.querySelectorAll('.svc-nav a[data-target]'));
  if (!links.length) return;
  var secs = links.map(function (a) { return document.getElementById(a.getAttribute('data-target')); });
  var nav = document.querySelector('.svc-nav');
  var darks = [].slice.call(document.querySelectorAll('.svc-layout .dark'));
  function mark() {
    var n = nav.getBoundingClientRect(), mid = n.top + n.height / 2;
    nav.classList.toggle('on-dark', darks.some(function (d) { var r = d.getBoundingClientRect(); return mid > r.top && mid < r.bottom; }));
    var line = window.innerHeight * 0.35, cur = 0;
    secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle('on', i === cur); });
  }
  window.addEventListener('scroll', mark, { passive: true });
  window.addEventListener('resize', mark);
  mark();
})();

// Services page, "How we work": clicking a step shows its description, clicking it again
// hides it. Other steps stay as they are; the halo marks the step opened last.
(function () {
  var steps = [].slice.call(document.querySelectorAll('.proc-step'));
  steps.forEach(function (s) {
    s.querySelector('button').addEventListener('click', function () {
      var open = !s.classList.contains('open');
      if (open) steps.forEach(function (x) { x.classList.remove('on'); });
      s.classList.toggle('on', open);
      s.classList.toggle('open', open);
      s.querySelector('button').setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
})();

// Who We Are, "Meet our team": each row of photos slides up only once the visitor has scrolled it
// into the lower part of the screen, so the second row waits for more scrolling.
(function () {
  var list = document.querySelector('.people');
  if (!list) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var items = [].slice.call(list.children);
  list.classList.add('slide');
  function check() {
    var line = window.innerHeight * 0.78;
    items = items.filter(function (li) {
      if (li.getBoundingClientRect().top < line) { li.classList.add('in'); return false; }
      return true;
    });
    if (!items.length) { window.removeEventListener('scroll', check); window.removeEventListener('resize', check); }
  }
  window.addEventListener('scroll', check, { passive: true });
  window.addEventListener('resize', check);
  check();
})();

// Home hero video: do not play it for people who prefer reduced motion
(function () {
  var v = document.querySelector('.hero-video');
  if (v && window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); }
})();

// Services page: opened from a home page "Read more" link (?open=<card>), that card's "What we do" starts open
(function () {
  var m = /[?&]open=([\w-]+)/.exec(location.search);
  if (!m) return;
  var card = document.getElementById(m[1]);
  var d = card && card.querySelector('details.svc-more');
  if (d) d.open = true;
})();

// Course units (English for doctors, OET weeks): choosing a title shows its topics in the middle.
// Each .units-x explorer works on its own.
(function () {
  [].forEach.call(document.querySelectorAll('.units-x'), function (box) {
    var tabs = [].slice.call(box.querySelectorAll('.unit-tab'));
    if (!tabs.length) return;
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });
    function show(i, focus) {
      tabs.forEach(function (t, k) {
        var on = k === i;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        if (on) t.removeAttribute('tabindex'); else t.setAttribute('tabindex', '-1');
        panels[k].hidden = !on;
      });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(i); });
      t.addEventListener('keydown', function (e) {
        var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (k) { e.preventDefault(); show((i + k + tabs.length) % tabs.length, true); }
      });
    });
    show(0);
  });
})();

// OET: Level 1 / 2 / 3 switcher above the week-by-week content
(function () {
  var btns = [].slice.call(document.querySelectorAll('.oet-lv'));
  if (!btns.length) return;
  var panes = btns.map(function (b) { return document.getElementById(b.getAttribute('aria-controls')); });
  function show(i, focus) {
    btns.forEach(function (b, k) {
      var on = k === i;
      b.setAttribute('aria-selected', on ? 'true' : 'false');
      if (on) b.removeAttribute('tabindex'); else b.setAttribute('tabindex', '-1');
      panes[k].hidden = !on;
    });
    if (focus) btns[i].focus();
  }
  btns.forEach(function (b, i) {
    b.addEventListener('click', function () { show(i); });
    b.addEventListener('keydown', function (e) {
      var k = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (k) { e.preventDefault(); show((i + k + btns.length) % btns.length, true); }
    });
  });
})();

// Home page only: no right-click menu or dragging on photos and the video, to discourage saving them.
// (This cannot stop screenshots or browser developer tools.)
(function () {
  if (!document.querySelector('.photo-hero')) return;   // the home page header
  var sel = 'img, video, picture, figure, .fc-item, .prog-media, .feat-media';
  document.addEventListener('contextmenu', function (e) { if (e.target.closest && e.target.closest(sel)) e.preventDefault(); });
  document.addEventListener('dragstart', function (e) { if (e.target.closest && e.target.closest(sel)) e.preventDefault(); });
})();

/* FAQ groups (<details name="...">): opening one closes the others, also in browsers without native support */
(function () {
  var items = [].slice.call(document.querySelectorAll('details.cm-faq[name]'));
  items.forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (!d.open) return;
      items.forEach(function (o) { if (o !== d && o.getAttribute('name') === d.getAttribute('name')) o.open = false; });
    });
  });
})();

// English for pandemics: card decks fan out on hover, focus or tap; only one deck open at a time.
(function () {
  var decks = [].slice.call(document.querySelectorAll('.efp-deck'));
  function set(d, on) {
    d.classList.toggle('open', on);
    d.setAttribute('aria-expanded', on ? 'true' : 'false');
  }
  function open(d) { decks.forEach(function (o) { set(o, o === d); }); }
  decks.forEach(function (d) {
    d.addEventListener('pointerenter', function (ev) { if (ev.pointerType === 'mouse') open(d); });
    d.addEventListener('pointerleave', function (ev) { if (ev.pointerType === 'mouse') set(d, false); });
    d.addEventListener('click', function () { if (!window.matchMedia('(hover: hover)').matches) { d.classList.contains('open') ? set(d, false) : open(d); } });
    d.addEventListener('focus', function () { if (d.matches(':focus-visible')) open(d); });
    d.addEventListener('blur', function () { set(d, false); });
    d.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') set(d, false); });
  });
})();

/* <details name="..."> groups: opening one closes the others (fallback for browsers without native support) */
(function () {
  document.querySelectorAll('details[name]').forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (!d.open) return;
      document.querySelectorAll('details[name="' + d.getAttribute('name') + '"]').forEach(function (o) {
        if (o !== d && o.open) o.open = false;
      });
    });
  });
})();

/* Leadership cards (modules and About UCL): a click anywhere on the card opens or closes its text */
(function () {
  document.querySelectorAll('.ld-ucl-card, .ld-mod, .sc-award').forEach(function (card) {
    var d = card.querySelector('details');
    if (!d) return;
    card.addEventListener('click', function (ev) {
      if (ev.target.closest('summary') || ev.target.closest('a')) return;   // the summary toggles by itself
      if (d.open && ev.target.closest('details')) return;                   // let readers select the open text
      d.open = !d.open;
    });
  });
})();
