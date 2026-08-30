/**
 * Theme + font switching for portfolio-forever.
 * Persists choices to localStorage, applies via data-* attributes.
 */
(function () {
  'use strict';

  var THEME_KEY = 'pf-theme';
  var FONT_KEY = 'pf-font';

  var THEMES = ['default', 'terminal', 'accessible'];
  var FONTS = [
    { id: 'inter', label: 'Inter' },
    { id: 'jetbrains', label: 'JetBrains Mono' },
    { id: 'space', label: 'Space Grotesk' },
  ];

  function applyTheme(theme) {
    var root = document.documentElement;
    if (theme === 'default') {
      root.removeAttribute('data-theme');
    } else {
      root.setAttribute('data-theme', theme);
    }
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
  }

  function applyFont(fontId) {
    var root = document.documentElement;
    if (fontId === 'inter') {
      root.removeAttribute('data-font');
    } else {
      root.setAttribute('data-font', fontId);
    }
    try { localStorage.setItem(FONT_KEY, fontId); } catch (e) {}
  }

  function init() {
    // Restore saved preferences
    var savedTheme = null;
    var savedFont = null;
    try {
      savedTheme = localStorage.getItem(THEME_KEY);
      savedFont = localStorage.getItem(FONT_KEY);
    } catch (e) {}

    if (savedTheme && THEMES.indexOf(savedTheme) !== -1) {
      applyTheme(savedTheme);
    }
    if (savedFont) {
      applyFont(savedFont);
    }

    // Listen for toggle events from the footer UI
    document.addEventListener('pf:theme-change', function (e) {
      applyTheme(e.detail.theme);
    });
    document.addEventListener('pf:font-change', function (e) {
      applyFont(e.detail.font);
    });
  }

  // Expose API globally
  window.PF = window.PF || {};
  window.PF.themes = THEMES;
  window.PF.fonts = FONTS;
  window.PF.setTheme = applyTheme;
  window.PF.setFont = applyFont;

  // Init on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
