/**
 * Nav interactions — mobile toggle, scroll-aware edge fades.
 */
(function () {
  'use strict';

  function init() {
    var nav = document.querySelector('.nav-links');
    if (!nav) return;

    // Keyboard shortcut: "/" focuses search / command palette
    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && !e.ctrlKey && !e.metaKey && !e.altKey) {
        var tag = document.activeElement.tagName;
        if (tag !== 'INPUT' && tag !== 'TEXTAREA') {
          e.preventDefault();
          // Dispatch command palette event
          window.dispatchEvent(new CustomEvent('open-command-palette'));
        }
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
