(function () {
  // Mobile menu
  var nav = document.getElementById('nav');
  var toggle = document.getElementById('menu-toggle');
  if (nav && toggle) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open);
      toggle.setAttribute('aria-label', open ? 'Close Menu' : 'Open Menu');
    });
    nav.querySelectorAll('.has-sub > button.drop').forEach(function (b) {
      b.addEventListener('click', function () {
        var expanded = b.parentNode.classList.toggle('expanded');
        b.setAttribute('aria-expanded', expanded);
      });
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Gallery lightbox
  var box = document.getElementById('lightbox');
  var items = Array.prototype.slice.call(document.querySelectorAll('[data-full]'));
  if (!box || !items.length || typeof box.showModal !== 'function') return;
  var image = document.getElementById('lb-img');
  var count = document.getElementById('lb-count');
  var current = 0;

  function show(i) {
    current = (i + items.length) % items.length;
    image.src = items[current].getAttribute('data-full');
    image.alt = items[current].querySelector('img').alt;
    count.textContent = (current + 1) + ' / ' + items.length;
  }
  items.forEach(function (btn, i) {
    btn.addEventListener('click', function () { show(i); box.showModal(); });
  });
  document.getElementById('lb-prev').addEventListener('click', function () { show(current - 1); });
  document.getElementById('lb-next').addEventListener('click', function () { show(current + 1); });
  document.getElementById('lb-close').addEventListener('click', function () { box.close(); });
  box.addEventListener('click', function (ev) { if (ev.target === box) box.close(); });
  box.addEventListener('close', function () { items[current].focus(); });
  document.addEventListener('keydown', function (ev) {
    if (!box.open) return;
    if (ev.key === 'ArrowLeft') show(current - 1);
    if (ev.key === 'ArrowRight') show(current + 1);
  });
})();
