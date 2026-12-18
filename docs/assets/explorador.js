
(() => {
  const root = document.querySelector('[data-explorador]');
  if (!root) return;
  const cfgEl = document.getElementById('explorador-config');
  if (!cfgEl) return;
  const cfg = JSON.parse(cfgEl.textContent);
  const i18n = cfg.i18n;
  const ySelect = root.querySelector('[data-expl-y]');
  const xSelect = root.querySelector('[data-expl-x]');
  const swapBtn = root.querySelector('[data-expl-swap]');
  const metricBtns = [...root.querySelectorAll('[data-expl-metric]')];
  const resetBtn = root.querySelector('[data-expl-reset]');
  const tableWrap = root.querySelector('[data-expl-table]');
  const noteEl = root.querySelector('[data-expl-note]');
  const presetBtns = [...root.querySelectorAll('[data-expl-preset-y]')];

  const activeYear = () => {
    const btn = document.querySelector('#global-controls [data-year-selector].is-active');
    return btn ? btn.dataset.yearSelector : '2025';
  };
  const state = {
    y: cfg.default[0],
    x: cfg.default[1],
    metric: 'row',
    year: activeYear(),
  };
  let data = null;
  let vars = {};
  let started = false;

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => (
    { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
  ));
  const fill = (tpl, vals) => tpl.replace(/\{(\w+)\}/g, (m, k) => (k in vals ? vals[k] : m));

  const load = () => {
    if (data) return Promise.resolve(data);
    if (window.WIGAR_EXPLORADOR) {
      data = window.WIGAR_EXPLORADOR;
      vars = {};
      data.variables.forEach((v) => { vars[v.key] = v; });
      return Promise.resolve(data);
    }
    return fetch(cfg.src)
      .then((res) => { if (!res.ok) throw new Error('HTTP ' + res.status); return res.json(); })
      .then((json) => {
        data = json;
        vars = {};
        data.variables.forEach((v) => { vars[v.key] = v; });
        return data;
      });
  };

  const populateSelects = () => {
    const groups = [...new Set(data.variables.map((v) => v.group))];
    [ySelect, xSelect].forEach((sel) => {
      sel.innerHTML = '';
      groups.forEach((group) => {
        const og = document.createElement('optgroup');
        og.label = group;
        data.variables.filter((v) => v.group === group).forEach((v) => {
          const opt = document.createElement('option');
          opt.value = v.key;
          opt.textContent = v.label;
          og.appendChild(opt);
        });
        sel.appendChild(og);
      });
    });
  };

  const syncControls = () => {
    ySelect.value = state.y;
    xSelect.value = state.x;
    metricBtns.forEach((btn) => {
      const active = btn.dataset.explMetric === state.metric;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    presetBtns.forEach((btn) => {
      btn.classList.toggle(
        'is-active',
        btn.dataset.explPresetY === state.y && btn.dataset.explPresetX === state.x
      );
    });
  };

  const pctText = (count, base) => {
    if (!count) return '0,0%';
    if (!base) return '\u2014';
    if (count === base) return '100%';
    return (Math.round(1000 * count / base) / 10).toFixed(1).replace('.', ',') + '%';
  };

  const render = () => {
    if (!data) return;
    const yi = data.fields.indexOf(state.y);
    const xi = data.fields.indexOf(state.x);
    const yDef = vars[state.y];
    const xDef = vars[state.x];
    const yLabels = Object.fromEntries(yDef.values);
    const xLabels = Object.fromEntries(xDef.values);
    const rows = data.rows.filter((r) => r[0] === state.year && r[1] === 'true');
    const counts = {};
    const rowTotals = {};
    const colTotals = {};
    let n = 0;
    rows.forEach((r) => {
      const a = r[yi];
      const b = r[xi];
      if (a == null || b == null) return;
      const k = a + '\u0001' + b;
      counts[k] = (counts[k] || 0) + 1;
      rowTotals[a] = (rowTotals[a] || 0) + 1;
      colTotals[b] = (colTotals[b] || 0) + 1;
      n++;
    });
    const rowVals = yDef.values.map(([code]) => code).filter((code) => rowTotals[code] > 0);
    const colVals = xDef.values.map(([code]) => code).filter((code) => colTotals[code] > 0);
    noteEl.textContent = fill(i18n.note, { year: state.year, n, filtro: i18n.industry })
      + '. ' + i18n.lowNote;

    if (!n || !rowVals.length || !colVals.length) {
      tableWrap.innerHTML = '<p class="muted expl-status">'
        + esc(fill(i18n.empty, { year: state.year })) + '</p>';
      return;
    }
    let maxRatio = 0;
    rowVals.forEach((a) => {
      colVals.forEach((b) => {
        const c = counts[a + '\u0001' + b] || 0;
        const base = state.metric === 'row' ? rowTotals[a] : colTotals[b];
        if (base && c) maxRatio = Math.max(maxRatio, c / base);
      });
    });
    const head = '<thead><tr><th scope="col">' + esc(i18n.corner) + '</th>'
      + colVals.map((b) => '<th scope="col">' + esc(xLabels[b] || b) + '</th>').join('')
      + '<th scope="col" class="expl-total">' + esc(i18n.total) + '</th></tr></thead>';
    const bodyRows = rowVals.map((a) => {
      const rt = rowTotals[a] || 0;
      const cells = colVals.map((b) => {
        const c = counts[a + '\u0001' + b] || 0;
        const ct = colTotals[b] || 0;
        let cls = '';
        let style = '';
        if (!c) {
          cls = 'expl-zero';
        } else if (c < 5) {
          cls = 'expl-low';
        } else {
          const base = state.metric === 'row' ? rt : ct;
          const ratio = maxRatio && base ? Math.min(1, (c / base) / maxRatio) : 0;
          const alpha = (0.06 + 0.34 * ratio).toFixed(2);
          style = ' style="background: rgba(182,255,46,' + alpha + ')"';
        }
        const text = pctText(c, state.metric === 'row' ? rt : ct) + (c > 0 && c < 5 ? '*' : '');
        return '<td class="' + cls + '"' + style + '>' + esc(text) + '</td>';
      }).join('');
      const rowTotalText = state.metric === 'row' ? pctText(rt, rt) : pctText(rt, n);
      return '<tr><th scope="row">' + esc(yLabels[a] || a) + '</th>' + cells
        + '<td class="expl-total">' + esc(rowTotalText) + '</td></tr>';
    }).join('');
    const totalRow = '<tr><td class="expl-total">' + esc(i18n.total) + '</td>'
      + colVals.map((b) => {
        const ct = colTotals[b] || 0;
        const text = state.metric === 'col' ? pctText(ct, ct) : pctText(ct, n);
        return '<td class="expl-total">' + esc(text) + '</td>';
      }).join('')
      + '<td class="expl-total">' + esc(pctText(n, n)) + '</td></tr>';
    tableWrap.innerHTML = '<table class="expl-table"><caption class="expl-caption">'
      + esc(yDef.label + ' \u00d7 ' + xDef.label + ' \u00b7 ' + state.year) + '</caption>'
      + head + '<tbody>' + bodyRows + totalRow + '</tbody></table>';
    syncControls();
  };

  const start = () => {
    if (started) return;
    started = true;
    tableWrap.innerHTML = '<p class="muted expl-status">' + esc(i18n.loading) + '</p>';
    load()
      .then(() => { populateSelects(); syncControls(); render(); })
      .catch(() => {
        tableWrap.innerHTML = '<p class="muted expl-status">' + esc(i18n.error) + '</p>';
      });
  };

  ySelect.addEventListener('change', () => {
    const prev = state.y;
    state.y = ySelect.value;
    if (state.y === state.x) state.x = prev;
    syncControls();
    render();
  });
  xSelect.addEventListener('change', () => {
    const prev = state.x;
    state.x = xSelect.value;
    if (state.x === state.y) state.y = prev;
    syncControls();
    render();
  });
  swapBtn.addEventListener('click', () => {
    const tmp = state.y;
    state.y = state.x;
    state.x = tmp;
    syncControls();
    render();
  });
  metricBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      state.metric = btn.dataset.explMetric;
      syncControls();
      render();
    });
  });
  presetBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      state.y = btn.dataset.explPresetY;
      state.x = btn.dataset.explPresetX;
      syncControls();
      render();
    });
  });
  resetBtn.addEventListener('click', () => {
    state.y = cfg.default[0];
    state.x = cfg.default[1];
    state.metric = 'row';
    syncControls();
    render();
  });
  document.addEventListener('yearchange', (event) => {
    if (event.detail && event.detail.year) {
      state.year = event.detail.year;
      if (started) render();
    }
  });

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      if (entries.some((entry) => entry.isIntersecting)) {
        io.disconnect();
        start();
      }
    }, { rootMargin: '400px' });
    io.observe(root);
  } else {
    start();
  }
})();
