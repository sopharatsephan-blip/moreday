/* ==========================================================================
   Aero Green Techs — Unified Theme & Navigation Controller
   - Uses Tailwind darkMode: 'class' (html.dark)
   - Persists selection in localStorage ('agt-theme')
   - Defaults to OS prefers-color-scheme on first visit
   - Controls all desktop & mobile theme toggle buttons + mobile drawer
   ========================================================================== */
(function () {
  var STORAGE_KEY = 'agt-theme';

  function getPreferredTheme() {
    try {
      var saved = localStorage.getItem(STORAGE_KEY);
      if (saved === 'dark' || saved === 'light') {
        return saved;
      }
    } catch (e) {}
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark';
    }
    return 'light';
  }

  function applyTheme(theme) {
    var isDark = theme === 'dark';
    if (isDark) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    updateToggleUI(isDark);
  }

  function updateToggleUI(isDark) {
    var buttons = document.querySelectorAll('[data-theme-toggle]');
    buttons.forEach(function (btn) {
      btn.setAttribute('aria-pressed', isDark ? 'true' : 'false');
      btn.setAttribute('title', isDark ? 'สลับเป็นโหมดสว่าง' : 'สลับเป็นโหมดมืด');
      btn.setAttribute('aria-label', isDark ? 'สลับเป็นโหมดสว่าง' : 'สลับเป็นโหมดมืด');

      var icon = btn.querySelector('[data-theme-icon]');
      if (icon) {
        icon.className = isDark
          ? 'fa-solid fa-sun text-amber-400 text-xs'
          : 'fa-solid fa-moon text-xs';
      }

      var label = btn.querySelector('[data-theme-label]');
      if (label) {
        label.textContent = isDark ? 'โหมดมืด: เปิด (กดเพื่อสลับสว่าง)' : 'โหมดสว่าง: เปิด (กดเพื่อสลับมืด)';
      }
    });
  }

  function toggleTheme() {
    var next = document.documentElement.classList.contains('dark') ? 'light' : 'dark';
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch (e) {}
    applyTheme(next);
  }

  function initThemeAndMenu() {
    applyTheme(getPreferredTheme());

    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      if (btn.dataset.themeBound === '1') return;
      btn.dataset.themeBound = '1';
      btn.addEventListener('click', toggleTheme);
    });

    // Listen to OS theme change only if user has not manually chosen a theme
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      var onChange = function (e) {
        try {
          if (localStorage.getItem(STORAGE_KEY)) return;
        } catch (err) {}
        applyTheme(e.matches ? 'dark' : 'light');
      };
      if (mq.addEventListener) {
        mq.addEventListener('change', onChange);
      } else if (mq.addListener) {
        mq.addListener(onChange);
      }
    }

    // Unified Mobile Drawer Toggle (ensures all 16 pages work even if inline script used wrong ID)
    var mobileBtn = document.getElementById('mobile-menu-btn');
    var mobileMenu = document.getElementById('mobile-menu');
    var menuIcon = document.getElementById('menu-icon');
    if (mobileBtn && mobileMenu && mobileBtn.dataset.agtMenuBound !== '1') {
      mobileBtn.dataset.agtMenuBound = '1';
      mobileBtn.addEventListener('click', function () {
        mobileMenu.classList.toggle('hidden');
        if (menuIcon) {
          menuIcon.className = mobileMenu.classList.contains('hidden')
            ? 'fa-solid fa-bars text-xl'
            : 'fa-solid fa-xmark text-xl';
        }
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initThemeAndMenu);
  } else {
    initThemeAndMenu();
  }
})();
