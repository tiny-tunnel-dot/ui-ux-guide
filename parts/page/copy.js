/* Copying, and closing the copy menu. The page reads the same without it. */
(function () {
  var menu = document.querySelector('.g-more'), said = document.getElementById('g-said'), quiet;
  var byHand = document.querySelector('.g-byhand'), box = byHand.querySelector('textarea'), from, opened;
  var copied;  // the button that says "Copied", if there is one: how to put its words back, and how to size it again

  function tell(words) {  // for screen readers. One clock, so an older message can't wipe a newer one
    clearTimeout(quiet);
    said.textContent = '';  // emptied first, or the same words twice might only be read once
    quiet = setTimeout(function () {
      said.textContent = words;
      quiet = setTimeout(function () { said.textContent = ''; }, 4000);
    }, 100);
  }

  function oldWay(text, button) {
    var spare = document.createElement('textarea'), ok = false;
    spare.value = text;
    spare.style.cssText = 'position:fixed;top:0;opacity:0';
    button.parentNode.appendChild(spare);
    spare.select();
    try { ok = document.execCommand('copy'); } catch (e) { /* ok stays false */ }
    button.focus({ preventScroll: true });
    spare.remove();
    return ok;
  }

  document.querySelectorAll('[data-copy]').forEach(function (button) {
    var label = button.querySelector('[data-label]'), was = label.textContent;
    var whole = /^(short|full)$/.test(button.dataset.copy), row = button.closest('.g-rule');
    var what = row ? row.querySelector('h4 span').textContent.replace(/\u00ad/g, '')  // without the hidden break
      : was.replace('Copy only ', '');
    function rest() {
      label.textContent = was;
      button.removeAttribute('data-copied');
      button.style.minHeight = '';
    }
    function say() {
      rest();
      var tall = button.getBoundingClientRect().height;  // 0 if its row or menu is closed
      button.style.minHeight = tall ? tall + 'px' : '';  // nothing below moves, unless big text needs the room
      label.textContent = whole ? 'Copied. Now paste it into your AI.' : 'Copied';
      button.setAttribute('data-copied', '');
    }
    button.addEventListener('click', function () {
      var text = button.dataset.copy.split(' ').map(function (name) {
        return document.querySelector('[data-text="' + name + '"]').textContent;
      }).join('');
      function done(worked) {
        if (copied) copied.rest();
        copied = null;
        if (!worked) {  // the browser said no: show the text, selected, to copy by hand
          from = button;
          box.value = text;
          opened = Date.now();
          document.documentElement.style.setProperty('--scroll-bar', innerWidth - document.documentElement.clientWidth + 'px');
          byHand.showModal();
          box.focus({ preventScroll: true });
          box.setSelectionRange(0, text.length);
          box.scrollTop = 0;
          return;
        }
        say();
        copied = { rest: rest, say: say };  // it stays until the next copy
        tell(whole ? label.textContent : 'Copied ' + what);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(oldWay(text, button)); });
      } else done(oldWay(text, button));
    });
  });
  addEventListener('resize', function () { if (copied) copied.say(); });  // a turned phone: its old height may be wrong now

  function outside(e) {
    var edge = byHand.getBoundingClientRect();
    return e.clientX < edge.left || e.clientX > edge.right || e.clientY < edge.top || e.clientY > edge.bottom;
  }
  // A tap outside closes it, but not a selection dragged out of the text, or the second half of a double-click
  var began = false;
  byHand.addEventListener('pointerdown', function (e) { began = outside(e) && Date.now() - opened > 500; });
  byHand.addEventListener('click', function (e) {
    if (began && e.target === byHand && outside(e)) byHand.close();
    began = false;
  });
  byHand.addEventListener('close', function () {
    (menu.contains(from) ? menu.querySelector('summary') : from).focus({ preventScroll: true });
  });

  document.addEventListener('click', function (e) {
    if (menu.open && !menu.contains(e.target)) menu.open = false;
  });
  menu.addEventListener('focusout', function (e) {  // tabbed out of it, either way
    if (e.relatedTarget && !menu.contains(e.relatedTarget)) menu.open = false;
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !menu.open) return;
    var inside = menu.contains(document.activeElement);
    menu.open = false;
    if (inside) menu.querySelector('summary').focus();
  });
})();
