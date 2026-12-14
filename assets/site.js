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
document.querySelectorAll('form.enquiry').forEach(function (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var status = form.querySelector('.form-status');
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var data = new FormData(form);
    var endpoint = form.getAttribute('data-endpoint');

    if (endpoint) {
      status.textContent = 'Sending…';
      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error();
          form.reset();
          status.textContent = 'Thank you. We have received your enquiry and will reply within two working days.';
        })
        .catch(function () {
          status.textContent = 'Sorry, something went wrong. Please email us at ' + form.getAttribute('data-email') + '.';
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
    var subject = 'Website enquiry' + (interestSel && interestSel.value ? ': ' + interestSel.options[interestSel.selectedIndex].text : '');
    location.href = 'mailto:' + form.getAttribute('data-email') +
      '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(lines.join('\n'));
    status.textContent = 'Your email app should now open with your enquiry ready to send.';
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
