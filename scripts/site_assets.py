# -*- coding: utf-8 -*-
"""CSS y JavaScript del sitio."""
from __future__ import annotations

from scripts.site_config import SITE_URL


def build_css() -> str:
    return """
:root {
  --bg: #1b0740;
  --bg-2: #240a52;
  --card: #2a0d5c;
  --card-2: #34106e;
  --text: #ffffff;
  --muted: #c9b8e8;
  --line: rgba(255,255,255,.14);
  --accent: #b6ff2e;
  --accent-2: #ff2d9b;
  --purple: #8b5cf6;
  --lilac: #c4b5fd;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: "Montserrat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  background: var(--bg); color: var(--text); line-height: 1.65; }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
main:focus { outline: none; }
.skip-link { position: absolute; left: 1rem; top: -4rem; z-index: 100; padding: .65rem 1rem;
  border-radius: .5rem; background: var(--accent); color: #1b0740; font-weight: 800; }
.skip-link:focus { top: 1rem; color: #1b0740; text-decoration: none; }
a { color: var(--accent); text-decoration: none; }
a:hover { color: var(--accent-2); }
.dev-banner { padding: .5rem 1rem; background: var(--accent); color: #1b0740;
  font-size: .85rem; font-weight: 800; line-height: 1.35; text-align: center; letter-spacing: .01em; }
.site-header { display: flex; flex-wrap: wrap; gap: 1rem; align-items: center; justify-content: space-between;
  padding: 1rem 1.5rem; background: rgba(27,7,64,.94); backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--line); position: sticky; top: 0; z-index: 10; }
.brand { font-weight: 900; font-size: 1.05rem; color: #fff; text-transform: uppercase; letter-spacing: .04em; }
nav { display: flex; flex-wrap: wrap; gap: .25rem; }
nav a { padding: .35rem .6rem; border-radius: .5rem; color: var(--muted); font-size: .92rem; font-weight: 600; }
nav a:hover, nav a.active { background: var(--accent); color: #1b0740; text-decoration: none; }
main { max-width: 1080px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
h1 { font-size: clamp(1.9rem, 4.6vw, 3.2rem); line-height: 1.05; margin: .2rem 0 .6rem; font-weight: 900; letter-spacing: -.04em; }
h2 { margin-top: 2.4rem; font-size: 1.45rem; font-weight: 800; }
h3 { margin-top: 1.6rem; font-weight: 700; }
p { max-width: none; }
.eyebrow { text-transform: uppercase; letter-spacing: .14em; font-size: .75rem; color: var(--accent-2); font-weight: 800; margin-bottom: .4rem; }
.lead { font-size: 1.12rem; color: var(--muted); max-width: none; }
.hl { color: var(--accent); }
.report-edition { font-size: 1.05rem; font-weight: 800; color: #fff; margin: .2rem 0 1.1rem; }
.report-edition span { color: var(--muted); font-weight: 600; }
.hero { padding: 1rem 0 .5rem; }
.landing { background: radial-gradient(circle at 15% 0%, rgba(255,45,155,.18), transparent 38%),
  radial-gradient(circle at 85% 0%, rgba(182,255,46,.12), transparent 35%);
  border-radius: 1rem; padding: 1rem 1.2rem 1.4rem; margin-top: .5rem; }
.welcome { background: linear-gradient(135deg, rgba(255,45,155,.14), rgba(182,255,46,.08));
  border: 1px solid var(--line); border-radius: .9rem; padding: 1rem 1.2rem; margin: 1.5rem 0 .25rem; }
.welcome p { margin: 0; max-width: none; color: #fff; }
.intro { background: linear-gradient(135deg, rgba(255,45,155,.12), rgba(139,92,246,.14));
  border: 1px solid var(--line); border-left: 5px solid var(--accent); border-radius: .9rem;
  padding: 1rem 1.2rem; margin: 1rem 0 2rem; }
.intro h2 { margin-top: 0; }
.intro p { max-width: none; }
.intro strong { color: var(--accent); }
.badges { display: flex; flex-wrap: wrap; gap: .5rem; margin: 1rem 0 1.4rem; }
.badge { background: rgba(182,255,46,.12); color: var(--accent); border: 1px solid rgba(182,255,46,.35);
  border-radius: 999px; padding: .2rem .7rem; font-size: .8rem; font-weight: 700; }
.actions { display: flex; flex-wrap: wrap; gap: .6rem; }
.button { background: var(--accent); color: #1b0740; padding: .6rem 1rem; border-radius: .6rem;
  font-weight: 800; display: inline-block; }
.button:hover { text-decoration: none; background: #d4ff6a; }
.button.secondary { background: transparent; color: #fff; border: 1px solid var(--line); }
.cards, .kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: .8rem; margin: 1.5rem 0; }
.card, .kpi { background: var(--card); border: 1px solid var(--line); border-radius: .8rem;
  padding: 1rem; display: flex; flex-direction: column; }
.card strong, .kpi strong { font-size: 1.5rem; color: #fff; }
.card span, .kpi span { color: var(--muted); font-size: .9rem; }
.kpi small { color: var(--muted); font-size: .75rem; margin-top: .15rem; }
.downloads { list-style: none; padding: 0; display: grid; gap: .35rem; }
.topic-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; margin: 1.5rem 0; }
.topic-card { display: flex; flex-direction: column; gap: .25rem; background: var(--card);
  border: 1px solid var(--line); border-radius: .9rem; padding: 1.2rem; color: #fff; transition: .15s ease; }
.topic-card:hover { text-decoration: none; border-color: var(--accent);
  box-shadow: 0 12px 30px rgba(0,0,0,.25); transform: translateY(-2px); }
.topic-number { font-size: .72rem; font-weight: 900; letter-spacing: .14em; color: var(--accent-2); }
.topic-card h2 { margin: .2rem 0; font-size: 1.25rem; color: #fff; }
.topic-card p { color: var(--muted); font-size: .92rem; margin: 0; }
.topic-card .stat { font-weight: 800; color: var(--accent); font-size: .9rem; margin-top: .4rem; }
.topic-card .arrow { font-size: .85rem; color: var(--accent-2); font-weight: 700; margin-top: auto; padding-top: .7rem; }
.topic-card[hidden] { display: none; }
.resource-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin: 1rem 0 2rem; }
.topic-card.resource { background: linear-gradient(135deg, rgba(182,255,46,.1), rgba(255,45,155,.14)); }
.podcast-section .lead { max-width: none; }
.episode-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin: 1.5rem 0; }
.episode-card { display: flex; flex-direction: column; background: var(--card); border: 1px solid var(--line);
  border-radius: .9rem; overflow: hidden; color: #fff; transition: transform .15s ease, border-color .15s ease; }
.episode-card:hover { text-decoration: none; border-color: var(--accent); transform: translateY(-2px); }
.episode-thumb { position: relative; display: block; aspect-ratio: 16 / 9; background: #12032e; overflow: hidden; }
.episode-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.episode-play { position: absolute; inset: 0; display: grid; place-items: center;
  font-size: 1.4rem; color: #fff; background: rgba(27,7,64,.35); transition: background .15s ease; }
.episode-card:hover .episode-play { background: rgba(255,45,155,.55); }
.episode-body { display: flex; flex-direction: column; gap: .35rem; padding: .85rem 1rem 1rem; }
.episode-tag { font-size: .72rem; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); }
.episode-title { font-weight: 700; line-height: 1.25; }
.episode-cta { margin-top: auto; padding-top: .5rem; font-size: .85rem; font-weight: 700; color: var(--accent-2); }
.topic-head { display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; margin-bottom: .5rem; }
.global-controls { position: sticky; top: 68px; z-index: 9; background: rgba(27,7,64,.95);
  backdrop-filter: blur(12px); border-bottom: 1px solid var(--line); padding: .6rem 0;
  display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; }
.year-control { display: flex; align-items: center; gap: .5rem; }
.year-label { font-size: .72rem; text-transform: uppercase; letter-spacing: .12em; color: var(--muted); font-weight: 800; }
.method-tag { background: rgba(182,255,46,.12); color: var(--accent); border: 1px solid rgba(182,255,46,.35);
  border-radius: 999px; padding: .3rem .7rem; font-size: .78rem; font-weight: 800; }
.method-note { margin: .75rem 0 .25rem; text-align: right; grid-column: 1 / -1; }
.segmented { display: inline-flex; background: rgba(255,255,255,.08); border-radius: 999px; padding: .25rem; gap: .15rem; }
.segmented-btn { border: 0; background: transparent; padding: .4rem .8rem; border-radius: 999px;
  font: inherit; font-size: .88rem; color: var(--muted); cursor: pointer; font-weight: 600;
  display: inline-flex; align-items: center; gap: .35rem; }
.expl-arrow { width: 1.1em; height: 1.1em; flex: none; color: var(--accent); overflow: visible; }
.expl-arrow path { fill: none; stroke: currentColor; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.expl-arrow-down { transform: rotate(90deg); }
.segmented-btn.is-active .expl-arrow { color: #1b0740; }
.segmented-btn.is-active { background: var(--accent); color: #1b0740; box-shadow: none; font-weight: 800; }
.segmented-btn.is-active .txt-tag { background: rgba(27,7,64,.14); border-color: rgba(27,7,64,.4); color: #1b0740; }
.button .txt-tag { background: rgba(27,7,64,.14); border-color: rgba(27,7,64,.4); color: #1b0740; }
.segmented-btn:focus-visible { outline: 2px solid var(--accent-2); outline-offset: 2px; }
.back-link { font-size: .9rem; color: var(--muted); }
.charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1rem; }
.chart { background: var(--card); border: 1px solid var(--line); border-radius: .8rem; padding: .6rem; }
.topic-section > .chart, .quality-section > .chart { margin-bottom: 1rem; }
.chart-wide { grid-column: 1 / -1; }
.chart svg { width: 100%; height: auto; display: block; }
.chart-title { font-size: 13px; font-weight: 800; fill: #fff; }
.chart-tag { font-size: 9px; font-weight: 800; fill: #ff8ad1; letter-spacing: .04em; }
.txt-tag { display: inline-block; vertical-align: middle; margin-right: .4rem; padding: .1rem .38rem;
  border-radius: .35rem; border: 1px solid rgba(255,45,155,.55); background: rgba(255,45,155,.18);
  color: #ffb3da; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: .62rem;
  font-weight: 700; letter-spacing: .02em; line-height: 1.4; white-space: nowrap; }
.axis { font-size: 10px; fill: var(--muted); }
.label { font-size: 10px; fill: var(--muted); }
.value { font-size: 10px; fill: #fff; font-weight: 700; }
.stack-value { font-size: 9px; fill: #fff; font-weight: 800; paint-order: stroke; stroke: #1b0740; stroke-width: 2px; }
.grid { stroke: rgba(255,255,255,.12); stroke-width: 1; }
.year-panel { display: none; }
.year-panel.is-active { display: block; }
.series-bar { opacity: .35; }
.series-bar.is-flat { opacity: 1; }
.series-bar.is-series-selected { opacity: 1; filter: drop-shadow(0 0 6px rgba(182,255,46,.35)); }
.value-inside { fill: #1b0740; font-size: 12px; font-weight: 800; }
.center { text-align: center; }
.chart-empty { padding: 2rem; text-align: center; color: var(--muted); display: flex; flex-direction: column; gap: .3rem; }
.area-evolution { display: flex; flex-direction: column; gap: .6rem; }
.area-select { display: flex; align-items: center; gap: .6rem; flex-wrap: wrap;
  font-size: .78rem; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.area-select select { font: inherit; font-size: .9rem; text-transform: none; letter-spacing: 0;
  color: #fff; background: var(--card-2); border: 1px solid var(--line); border-radius: .5rem; padding: .4rem .7rem; }
.area-panel { display: none; }
.area-panel.is-active { display: block; }
.todo-bar { background: var(--bg); border-bottom: 1px solid var(--line); padding: .8rem 0 1rem; margin-bottom: 1rem; }
.todo-link { margin: 1.5rem 0; }
.js .topic-section:not(.is-active), .js .special-section:not(.is-active), .js #todo-bar:not(.is-active) { display: none; }
.js body.is-topic #temas, .js body.is-special #temas { display: none; }
.js body.is-todo #temas, .js body.is-todo .special-section { display: none; }
.js body.is-todo .topic-section { display: block; }
.js body.is-todo .topic-section .back-link { display: none; }
table { width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--line);
  border-radius: .6rem; overflow: hidden; font-size: .92rem; color: #fff; }
th, td { text-align: left; padding: .55rem .7rem; border-bottom: 1px solid var(--line); vertical-align: top; }
th { background: rgba(255,255,255,.06); font-size: .82rem; text-transform: uppercase; letter-spacing: .04em; color: var(--muted); }
tr:last-child td { border-bottom: none; }
.table-wrap { overflow-x: auto; }
.explorador { background: var(--card); border: 1px solid var(--line); border-radius: .9rem;
  padding: 1.2rem; margin: 2rem 0 2.5rem; }
.explorador-teaser { background: linear-gradient(135deg, rgba(182,255,46,.10), rgba(255,45,155,.14));
  border: 1px solid var(--line); border-radius: .9rem; padding: 1.2rem 1.4rem; margin: 2rem 0 2.5rem; }
.explorador-teaser h2 { margin: .2rem 0 .3rem; }
.explorador-teaser .lead { margin: 0 0 .9rem; }
.expl-teaser-action { margin: 0; }
.explorador-head { margin: 1rem 0 0; }
.explorador-head h1 { margin: .2rem 0 .4rem; }
.explorador-head .back-link { display: inline-block; margin-bottom: .8rem; }
.explorador h2 { margin-top: .2rem; }
.expl-controls { display: flex; align-items: flex-end; gap: .8rem; flex-wrap: wrap; margin: 1rem 0 .6rem; }
.expl-controls-sub { align-items: center; gap: 1rem; margin-top: .4rem; }
.expl-field { display: flex; flex-direction: column; gap: .3rem; font-size: .72rem; font-weight: 800;
  letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
.expl-field select { font: inherit; font-size: .92rem; text-transform: none; letter-spacing: 0; color: #fff;
  background: var(--card-2); border: 1px solid var(--line); border-radius: .5rem;
  padding: .45rem .7rem; min-width: 210px; }
.expl-swap { font-size: 1.1rem; line-height: 1; color: var(--accent); background: rgba(255,255,255,.06);
  border: 1px solid var(--line); border-radius: .5rem; padding: .5rem .7rem; cursor: pointer; }
.expl-swap:hover { border-color: var(--accent); }
.expl-check { display: inline-flex; align-items: center; gap: .45rem; font-size: .86rem;
  color: var(--muted); cursor: pointer; }
.expl-check input { accent-color: var(--accent); width: 1rem; height: 1rem; }
.area-gender-controls { display: flex; flex-wrap: wrap; align-items: center; gap: .45rem .9rem; margin: .2rem 0 .8rem; }
.area-gender-label { font-size: .72rem; font-weight: 800; letter-spacing: .08em;
  text-transform: uppercase; color: var(--muted); }
.area-gender-option { display: inline-flex; align-items: center; gap: .35rem; font-size: .82rem;
  color: var(--muted); cursor: pointer; }
.area-gender-option input { accent-color: var(--accent); width: 1rem; height: 1rem; }
.area-gender-option input:disabled + span { opacity: .45; }
.expl-actions { display: flex; gap: .5rem; flex-wrap: wrap; margin-left: auto; }
.expl-actions .button { padding: .45rem .8rem; font-size: .85rem; }
.expl-actions .button[disabled] { opacity: .45; cursor: default; }
.expl-presets { display: flex; align-items: center; flex-wrap: wrap; gap: .45rem; margin: .8rem 0 1rem; }
.expl-presets-label { font-size: .72rem; font-weight: 800; letter-spacing: .08em;
  text-transform: uppercase; color: var(--muted); margin-right: .2rem; }
.expl-preset { font: inherit; font-size: .8rem; font-weight: 700; color: #fff; background: rgba(255,255,255,.06);
  border: 1px solid var(--line); border-radius: 999px; padding: .3rem .7rem; cursor: pointer; }
.expl-preset:hover { border-color: var(--accent); }
.expl-preset.is-active { background: var(--accent); color: #1b0740; border-color: var(--accent); }
.expl-table-wrap { max-height: 560px; overflow: auto; border: 1px solid var(--line);
  border-radius: .7rem; background: var(--card-2); }
.expl-table-wrap table { border: 0; border-radius: 0; width: auto; min-width: 100%;
  font-size: .86rem; background: transparent; }
.expl-table-wrap th, .expl-table-wrap td { padding: .45rem .65rem; white-space: nowrap;
  border-bottom: 1px solid var(--line); }
.expl-table-wrap thead th { position: sticky; top: 0; z-index: 2; background: var(--card); vertical-align: bottom; }
.expl-table-wrap tbody th { position: sticky; left: 0; z-index: 1; background: var(--card);
  text-transform: none; letter-spacing: 0; font-size: .86rem; color: #fff; font-weight: 700; text-align: left; }
.expl-table-wrap thead th:first-child { left: 0; z-index: 3; color: var(--muted); }
.expl-table-wrap td { text-align: right; font-variant-numeric: tabular-nums; }
.expl-table-wrap .expl-total { font-weight: 800; background: rgba(255,255,255,.07); }
.expl-table-wrap .expl-low { color: var(--muted); font-style: italic; }
.expl-table-wrap .expl-zero { color: rgba(255,255,255,.28); }
.expl-status { margin: 0; padding: 1.2rem; text-align: center; }
.expl-note { margin: .6rem 0 0; font-size: .82rem; }
.expl-caption { position: absolute; width: 1px; height: 1px; overflow: hidden;
  clip: rect(0 0 0 0); white-space: nowrap; }
code { background: rgba(255,255,255,.08); padding: .1rem .3rem; border-radius: .3rem; font-size: .9em; color: var(--accent); }
pre { background: #12032e; color: #e2e8f0; padding: 1rem; border-radius: .6rem; overflow-x: auto; }
pre code { background: none; color: inherit; padding: 0; }
blockquote { border-left: 4px solid var(--accent-2); margin: 1rem 0; padding: .4rem 1rem;
  background: rgba(255,45,155,.12); color: #fff; }
.callout { background: var(--card); border: 1px solid var(--line); border-left: 4px solid var(--accent);
  border-radius: .6rem; padding: .2rem 1.2rem 1rem; margin-top: 2rem; }
.muted { color: var(--muted); }
.prose { max-width: 820px; }
.prose table { margin: 1rem 0; }
.topic-section, #podcast { scroll-margin-top: 140px; }
.topic-section:focus, #podcast:focus, #todo-bar:focus { outline: none; }
footer { border-top: 1px solid var(--line); padding: 1.5rem; text-align: center; color: var(--muted); font-size: .85rem; }
footer p { max-width: none; margin: .25rem 0; }
@media (max-width: 720px) {
  .resource-grid { grid-template-columns: 1fr; }
  .expl-field { width: 100%; }
  .expl-field select { width: 100%; min-width: 0; }
  .expl-actions { margin-left: 0; }
  .expl-swap { align-self: flex-end; }
  .site-header { padding: .8rem 1rem; }
  main { padding: 1.2rem 1rem 3rem; }
  .global-controls { top: 58px; }
  .landing { padding: .8rem .8rem 1rem; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    transition-duration: .01ms !important;
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
  }
}
"""


def build_js() -> str:
    return """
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
"""


def build_explorador_js() -> str:
    return r"""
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
"""


def build_favicon() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Encuesta WIGAR">
  <rect width="64" height="64" rx="14" fill="#1b0740"/>
  <rect x="11" y="36" width="8" height="16" rx="2" fill="#ff2d9b"/>
  <rect x="23" y="24" width="8" height="28" rx="2" fill="#8b5cf6"/>
  <rect x="35" y="16" width="8" height="36" rx="2" fill="#b6ff2e"/>
  <rect x="47" y="30" width="8" height="22" rx="2" fill="#c4b5fd"/>
</svg>
"""


def build_robots() -> str:
    return f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}sitemap.xml
"""


def build_sitemap() -> str:
    pages = [
        "",
        "explorador.html",
        "datasets.html",
        "codebook.html",
        "metodologia.html",
        "privacidad.html",
        "proceso.html",
        "decisiones.html",
        "modelos.html",
        "glosario.html",
    ]
    urls = "\n".join(f"  <url><loc>{SITE_URL}{page}</loc></url>" for page in pages)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""
