(function () {
  function init() {
    if (document.getElementById('agt-social')) return;
    var css = document.createElement('style');
    css.textContent =
      '#agt-social{position:fixed;right:1rem;bottom:1.5rem;z-index:40;display:flex;flex-direction:column;gap:.625rem}' +
      '#agt-social a{width:2.5rem;height:2.5rem;border-radius:999px;display:flex;align-items:center;justify-content:center;color:#fff;box-shadow:0 8px 15px rgba(0,0,0,.25);transition:transform .2s}' +
      '#agt-social a:hover{transform:scale(1.1)}' +
      'html.dark #agt-social a{border:1px solid rgba(255,255,255,.35)}' +
      '@media(max-width:640px){#agt-social{right:.5rem;gap:.4rem}#agt-social a{width:2.125rem;height:2.125rem}body{padding-bottom:14rem}}';
    document.head.appendChild(css);

    var items = [
      ['Facebook', 'https://facebook.com', '#1877F2', 'fa-facebook-f'],
      ['LINE Official', 'https://line.me', '#06C755', 'fa-line'],
      ['YouTube', 'https://youtube.com', '#FF0000', 'fa-youtube'],
      ['Instagram', 'https://instagram.com',
       'linear-gradient(to top right,#f09433,#dc2743,#bc1888)', 'fa-instagram'],
      ['TikTok', 'https://tiktok.com', '#0f172a', 'fa-tiktok']
    ];
    var box = document.createElement('div');
    box.id = 'agt-social';
    items.forEach(function (x) {
      var a = document.createElement('a');
      a.href = x[1];
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.title = x[0];
      a.setAttribute('aria-label', x[0]);
      a.style.background = x[2];
      var i = document.createElement('i');
      i.className = 'fa-brands ' + x[3];
      a.appendChild(i);
      box.appendChild(a);
    });
    document.body.appendChild(box);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
