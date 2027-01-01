/* Remembers the color choice. The switch itself is plain CSS and works without this. */
(function () {
  var key = 'field-guide-colors', saved = null;
  try { saved = localStorage.getItem(key); } catch (e) { /* storage is blocked: start with the first set */ }
  document.querySelectorAll('input[name=colors]').forEach(function (choice) {
    if (choice.id === saved) choice.checked = true;
    choice.addEventListener('change', function () {
      try { localStorage.setItem(key, choice.id); } catch (e) { /* it just isn't remembered */ }
    });
  });
})();
