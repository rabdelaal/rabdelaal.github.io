(function () {
    function applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        const meta = document.querySelector('meta[name="theme-color"]');
        if (meta) meta.setAttribute('content', theme === 'light' ? '#f6f1e7' : '#06090e');
        const btn = document.getElementById('theme-toggle');
        if (btn) {
            const isLight = theme === 'light';
            btn.setAttribute('aria-pressed', String(isLight));
            btn.title = isLight ? 'Switch to dark theme' : 'Switch to light theme';
            btn.textContent = isLight ? '◐' : '◑';
        }
    }
    function getStoredTheme() {
        try { return localStorage.getItem('theme') || 'dark'; } catch { return 'dark'; }
    }
    function storeTheme(theme) {
        try { localStorage.setItem('theme', theme); } catch {}
    }
    function init() {
        applyTheme(getStoredTheme());
        const btn = document.getElementById('theme-toggle');
        if (btn) {
            btn.addEventListener('click', function () {
                const next = (document.documentElement.getAttribute('data-theme') === 'light') ? 'dark' : 'light';
                applyTheme(next);
                storeTheme(next);
            });
        }
    }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();
