
(() => {
  const topics = [...document.querySelectorAll('.topic-section')];
  const todoBar = document.getElementById('todo-bar');
  const defaultYear = '2025';

  const setYear = (scope, year) => {
    scope.querySelectorAll('[data-year-panel]').forEach((panel) => {
      panel.classList.toggle('is-active', panel.dataset.yearPanel === year);
    });
    scope.querySelectorAll('[data-year-selector]').forEach((btn) => {
      const active = btn.dataset.yearSelector === year;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    scope.querySelectorAll('[data-series-year]').forEach((bar) => {
      bar.classList.toggle('is-series-selected', bar.dataset.seriesYear === year);
    });
    scope.querySelectorAll('.topic-card[data-topic-years]').forEach((card) => {
      if (card.dataset.topicAlways === 'true') {
        card.hidden = false;
        return;
      }
      const years = (card.dataset.topicYears || '').split(',').filter(Boolean);
      card.hidden = years.length > 0 && !years.includes(year);
    });
    document.dispatchEvent(new CustomEvent('yearchange', { detail: { year } }));
  };

  const clear = () => {
    document.body.classList.remove('is-topic', 'is-special', 'is-todo');
    topics.forEach((t) => t.classList.remove('is-active'));
    if (todoBar) todoBar.classList.remove('is-active');
  };

  const focusTarget = (el) => {
    if (!el) return;
    try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); }
  };

  const scrollToSection = (id) => {
    const doScroll = () => {
      const el = document.getElementById(id);
      if (!el) { window.scrollTo({ top: 0, behavior: 'auto' }); return; }
      const header = document.querySelector('.site-header');
      const controls = document.getElementById('global-controls');
      const offset = (header ? header.offsetHeight : 0) + (controls ? controls.offsetHeight : 0) + 8;
      const top = el.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top: Math.max(0, top), behavior: 'auto' });
    };
    requestAnimationFrame(() => requestAnimationFrame(doScroll));
  };

  const showTopic = (id) => {
    const target = document.getElementById(id);
    if (!target || !target.classList.contains('topic-section')) return false;
    clear();
    document.body.classList.add('is-topic');
    target.classList.add('is-active');
    focusTarget(target);
    document.title = (target.dataset.title || id) + ' · Encuesta WIGAR';
    return true;
  };

  const showPodcast = () => {
    const podcast = document.getElementById('podcast');
    if (!podcast) return false;
    clear();
    document.body.classList.add('is-special');
    podcast.classList.add('is-active');
    focusTarget(podcast);
    document.title = 'Notas del parche · Encuesta WIGAR';
    return true;
  };

  const showTodo = () => {
    if (!todoBar) return false;
    clear();
    document.body.classList.add('is-todo');
    todoBar.classList.add('is-active');
    focusTarget(todoBar);
    document.title = 'Quiero verlo todo · Encuesta WIGAR';
    return true;
  };

  const route = () => {
    const hash = location.hash.replace('#', '');
    if (hash === 'todo') { showTodo(); return; }
    if (hash === 'podcast') { showPodcast(); return; }
    if (hash && showTopic(hash)) return;
    clear();
    if (document.getElementById('temas')) document.title = 'Tablero · Encuesta WIGAR';
  };

  window.addEventListener('hashchange', route);
  window.addEventListener('popstate', route);
  if (document.readyState !== 'loading') route();
  else document.addEventListener('DOMContentLoaded', route);

  document.addEventListener('change', (event) => {
    const select = event.target.closest('[data-area-select]');
    if (!select) return;
    const scope = select.closest('.area-evolution');
    if (!scope) return;
    scope.querySelectorAll('[data-area-panel]').forEach((panel) => {
      panel.classList.toggle('is-active', panel.dataset.areaPanel === select.value);
    });
  });

  document.addEventListener('click', (event) => {
    const anchor = event.target.closest('a[href^="#"]');
    if (anchor) {
      event.preventDefault();
      history.pushState(null, '', anchor.getAttribute('href'));
      route();
      return;
    }
    const yearBtn = event.target.closest('[data-year-selector]');
    if (yearBtn) {
      const year = yearBtn.dataset.yearSelector;
      if (yearBtn.closest('#global-controls') || yearBtn.closest('#todo-bar')) {
        setYear(document, year);
      } else {
        const scope = yearBtn.closest('[data-year-scope]');
        if (scope) setYear(scope, year);
      }
      return;
    }
  });

  setYear(document, defaultYear);

  const areaGenderRoot = document.querySelector('[data-area-gender-root]');
  if (areaGenderRoot) {
    const areaCfgEl = document.getElementById('roles-area-gender-data');
    if (areaCfgEl) {
      const cfg = JSON.parse(areaCfgEl.textContent);
      const boxes = [...areaGenderRoot.querySelectorAll('[data-area-gender-option]')];
      const chartEl = areaGenderRoot.querySelector('[data-area-gender-chart]');
      const areaByCode = {};
      cfg.areas.forEach((a) => { areaByCode[a.code] = a; });
      const selectedCodes = () => boxes.filter((b) => b.checked).map((b) => b.value);
      const syncDisabled = () => {
        const count = selectedCodes().length;
        boxes.forEach((b) => { b.disabled = count >= 3 && !b.checked; });
      };
      const escHtml = (s) => String(s).replace(/[&<>"']/g, (c) => (
        { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
      ));
      const renderAreaGender = () => {
        const codes = selectedCodes().slice(0, 3);
        const width = 760, height = 380, left = 56, right = 24, top = 64, bottom = 56;
        const plotW = width - left - right, plotH = height - top - bottom;
        const n = Math.max(codes.length, 1);
        const step = plotW / n;
        const barW = step * 0.55;
        let svg = '<svg viewBox="0 0 ' + width + ' ' + height + '" role="img" aria-label="' + escHtml(cfg.title) + '">';
        svg += '<text x="' + left + '" y="24" class="chart-title">' + escHtml(cfg.title) + '</text>';
        if (cfg.tag) svg += '<text x="' + (width - 16) + '" y="24" text-anchor="end" class="chart-tag">tag ' + escHtml(cfg.tag) + '</text>';
        cfg.series.forEach((g, gi) => {
          const lx = left + gi * 155;
          svg += '<rect x="' + lx + '" y="42" width="12" height="12" rx="2" fill="' + cfg.colors[gi] + '"/>';
          svg += '<text x="' + (lx + 16) + '" y="52" class="label">' + escHtml(cfg.labels[g] || g) + '</text>';
        });
        for (let grid = 0; grid < 5; grid++) {
          const y = top + plotH - plotH * grid / 4;
          svg += '<line x1="' + left + '" y1="' + y.toFixed(1) + '" x2="' + (width - right) + '" y2="' + y.toFixed(1) + '" class="grid"/>';
          svg += '<text x="' + (left - 8) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="end" class="axis">' + (grid * 25) + '%</text>';
        }
        codes.forEach((code, idx) => {
          const area = areaByCode[code];
          if (!area) return;
          const total = cfg.series.reduce((sum, g) => sum + (area.counts[g] || 0), 0) || 1;
          let yCursor = top + plotH;
          const x = left + step * idx + (step - barW) / 2;
          cfg.series.forEach((g, gi) => {
            const val = 100 * (area.counts[g] || 0) / total;
            const h = plotH * val / 100;
            yCursor -= h;
            svg += '<rect x="' + x.toFixed(1) + '" y="' + yCursor.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + cfg.colors[gi] + '"/>';
            if (h > 22) svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (yCursor + h / 2 + 4).toFixed(1) + '" text-anchor="middle" class="stack-value">' + val.toFixed(0) + '%</text>';
          });
          svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (height - bottom + 22) + '" text-anchor="middle" class="label">' + escHtml(area.label) + '</text>';
        });
        svg += '</svg>';
        chartEl.innerHTML = svg;
      };
      boxes.forEach((box) => {
        box.addEventListener('change', () => {
          if (selectedCodes().length > 3) box.checked = false;
          if (selectedCodes().length === 0) box.checked = true;
          syncDisabled();
          renderAreaGender();
        });
      });
      syncDisabled();
    }
  }
})();
