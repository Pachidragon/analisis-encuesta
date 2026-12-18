# -*- coding: utf-8 -*-
"""Smoke tests del sitio generado."""
import unittest

from etl import config


class TestSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = (config.DOCS_DIR / "index.html").read_text(encoding="utf-8")
        cls.datasets = (config.DOCS_DIR / "datasets.html").read_text(encoding="utf-8")
        cls.js = (config.DOCS_DIR / "assets" / "app.js").read_text(encoding="utf-8")

    def test_landing(self):
        self.assertIn("¿Sobre qué tema querés explorar?", self.index)
        for topic in ["salarios", "paridad", "condiciones", "roles", "comunidad", "todo"]:
            self.assertIn(f'href="#{topic}"', self.index)
        self.assertNotIn('href="#calidad"', self.index)
        self.assertNotIn('href="#sintesis"', self.index)

    def test_intro(self):
        self.assertIn("Encuesta a trabajadores de videojuegos en", self.index)
        self.assertIn('class="hl">Argentina</span>', self.index)
        self.assertIn("¿Cuál es el objetivo?", self.index)
        self.assertIn("100% anónima", self.index)
        self.assertIn("https://sites.google.com/view/trabajadoresenvjargentina/informes", self.index)

    def test_welcome(self):
        self.assertNotIn("¡Bienvenide!", self.index)
        self.assertIn("Este es un proyecto de análisis de datos", self.index)
        self.assertIn("Women in Games Argentina", self.index)
        self.assertIn("mpazrozen@gmail.com", self.index)
        self.assertIn("herramientas de IA", self.index)
        self.assertLess(self.index.index('class="resource-grid"'), self.index.index('class="welcome"'))

    def test_recursos(self):
        self.assertIn("Más allá de los datos", self.index)
        self.assertIn("Informes sobre las encuestas", self.index)
        self.assertIn("https://sites.google.com/view/trabajadoresenvjargentina/informes", self.index)
        self.assertIn("Notas del parche", self.index)
        self.assertIn("Karen Vazquez", self.index)
        self.assertIn('href="#podcast"', self.index)

    def test_podcast(self):
        self.assertIn('id="podcast"', self.index)
        for vid in ["G6Y8jIIt_zg", "wXZYPgm792U", "j-EeQKg3vzk"]:
            self.assertIn(f"i.ytimg.com/vi/{vid}/", self.index)
            self.assertIn(f"watch?v={vid}", self.index)
        self.assertIn("PLZRDdqcYhNg0", self.index)
        self.assertIn("episode-card", self.index)

    def test_topic_sections(self):
        for topic in ["salarios", "paridad", "condiciones", "roles", "comunidad"]:
            self.assertIn(f'<section id="{topic}" class="topic-section"', self.index)
        self.assertIn('id="todo-bar"', self.index)
        self.assertNotIn('id="sintesis"', self.index)
        self.assertNotIn('id="calidad" class="topic-section"', self.index)
        self.assertIn("Condiciones de trabajo", self.index)
        self.assertNotIn("Clima laboral", self.index)

    def test_global_controls(self):
        self.assertIn('id="global-controls"', self.index)
        self.assertIn('data-year-selector="2025"', self.index)
        self.assertIn('data-year-selector="2023"', self.index)
        self.assertIn('data-year-selector="2024"', self.index)

    def test_series(self):
        self.assertIn('data-series-year="2025"', self.index)
        self.assertIn("is-series-selected", self.index)

    def test_sin_mep(self):
        self.assertNotIn("data-salary-panel", self.index)
        self.assertNotIn("data-salary-series", self.index)
        self.assertNotIn("MEP", self.index)
        self.assertNotIn('class="method-tag"', self.index)

    def test_sin_2022a_en_tablero(self):
        self.assertNotIn("2022a</text>", self.index)

    def test_calidad_en_datasets(self):
        self.assertIn('id="calidad-datos"', self.datasets)
        self.assertIn("data-year-scope", self.datasets)
        self.assertIn('data-year-selector="2022b"', self.datasets)
        self.assertIn("Calidad del dato", self.datasets)

    def test_datasets_composicion(self):
        self.assertIn("Composición de género por año", self.datasets)
        self.assertIn("Composición de seniority por año", self.datasets)
        self.assertNotIn("Género homologado", self.datasets)

    def test_datasets_2022a(self):
        self.assertIn("2022a</text>", self.datasets)
        self.assertIn("No se usa en el Tablero", self.datasets)

    def test_condiciones_de_trabajo(self):
        self.assertIn('id="condiciones"', self.index)
        for title in ["Pluriempleo — 2025", "Actividad de la empresa", "Origen de la empresa",
                      "Tipo de contrato de trabajo", "Conformidad con la condición contractual",
                      "Tipo de aporte según situación contractual", "Aportes jubilatorios",
                      "Duración de la jornada de trabajo", "Derechos laborales — 2025"]:
            self.assertIn(f'class="chart-title">{title}</text>', self.index)
        self.assertIn("Trabajo en videojuegos y perfil de la empresa, institución o cliente", self.index)
        self.assertIn("Licencia por adopción", self.index)
        # El gráfico de aportes jubilatorios es torta (path/circle).
        aportes_idx = self.index.index('class="chart-title">Aportes jubilatorios</text>')
        self.assertIn("<path", self.index[aportes_idx:aportes_idx + 1500])

    def test_paridad_ampliada(self):
        self.assertIn("Realización de horas extras por género — 2025", self.index)
        self.assertIn("Acciones en los últimos 12 meses por género — 2025", self.index)
        self.assertIn("Existencia de protocolo de género", self.index)
        self.assertIn("Cursos y charlas de capacitación", self.index)
        self.assertIn("Recursos y apoyo para procesos de transición", self.index)

    def test_roles_genero_por_area(self):
        self.assertIn('data-area-gender-root', self.index)
        self.assertIn('id="roles-area-gender-data"', self.index)
        self.assertIn("Distribución de género por área — 2025", self.index)
        self.assertIn('data-area-gender-option value="arte" checked', self.index)
        self.assertIn('data-area-gender-option value="desarrollo" checked', self.index)
        self.assertIn('data-area-gender-option value="management" checked', self.index)
        self.assertIn("hasta 3", self.index)

    def test_caracterizacion_ampliada(self):
        self.assertIn("Antigüedad en la industria", self.index)
        self.assertIn("Nivel de experiencia", self.index)

    def test_salario_moneda(self):
        self.assertIn("Moneda principal de cobro — 2025", self.index)
        self.assertIn("Pesos (ARS)", self.index)

    def test_comunidad_sentidos_e_ingresos(self):
        self.assertIn("Sentidos asociados a la idea de comunidad — 2025", self.index)
        self.assertIn("Ingresos por publicación de videojuegos independientes — 2025", self.index)
        self.assertIn("Apoyo y contención", self.index)

    def test_js(self):
        for needle in ["data-year-selector", "data-series-year", "is-series-selected",
                       "data-area-select", "data-area-panel", "data-area-gender-option",
                       "roles-area-gender-data", "data-area-gender-chart"]:
            self.assertIn(needle, self.js)
        self.assertIn("data-area-select", self.index)
        self.assertIn("data-area-panel", self.index)
        self.assertIn("hash === 'podcast'", self.js)

    def test_caracterizacion_socio_demografica(self):
        self.assertIn('id="caracterizacion"', self.index)
        self.assertIn("Caracterización Socio-Demográfica", self.index)
        for title in ["Participación por género", "Edad", "Jurisdicción de residencia",
                      "Máximo nivel educativo", "Forma de trabajo"]:
            self.assertIn(f'class="chart-title">{title}</text>', self.index)
        # Muestra 2025: 373 + 45 = 418, no las 501 respuestas totales.
        self.assertIn("n=418", self.index)
        self.assertIn("373 trabajando activamente", self.index)
        self.assertIn("45 con hasta seis meses", self.index)
        self.assertIn("Varón cis (n=243)", self.index)
        self.assertIn(">31.8%<", self.index)
        self.assertIn(">68.9%<", self.index)

    def test_formacion(self):
        self.assertIn('id="formacion"', self.index)
        self.assertIn('href="#formacion"', self.index)
        for title in ["La vía de aprendizaje", "Formación de grado en videojuegos por género",
                      "Tipo de formación", "¿Dónde estudian? Listado de instituciones"]:
            self.assertIn(f'class="chart-title">{title}</text>', self.index)
        self.assertIn("Autodidacta", self.index)
        self.assertIn("n=329", self.index)
        self.assertIn("Image Campus", self.index)

    def test_archivos_existen(self):
        for name in ["index.html", "explorador.html", "datasets.html", "codebook.html", "metodologia.html", "privacidad.html"]:
            self.assertTrue((config.DOCS_DIR / name).exists(), name)

    def test_metadatos_y_accesibilidad(self):
        for name in ["index.html", "explorador.html", "datasets.html", "codebook.html",
                     "metodologia.html", "privacidad.html", "proceso.html"]:
            html = (config.DOCS_DIR / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertIn('<meta name="description" content="', html)
                self.assertIn('<link rel="canonical" href="https://pachidragon.github.io/analisis-encuesta/', html)
                self.assertIn('property="og:title"', html)
                self.assertIn('name="twitter:card"', html)
                self.assertIn('rel="icon" href="assets/favicon.svg"', html)
                self.assertIn('class="skip-link" href="#contenido"', html)
                self.assertIn('<main id="contenido" tabindex="-1">', html)
                self.assertIn('<nav aria-label="Navegación principal">', html)
        for name in ["index.html", "datasets.html", "codebook.html", "metodologia.html",
                     "privacidad.html", "proceso.html"]:
            html = (config.DOCS_DIR / name).read_text(encoding="utf-8")
            self.assertIn('aria-current="page"', html, name)

    def test_aviso_en_desarrollo(self):
        for name in ["index.html", "explorador.html", "datasets.html", "codebook.html",
                     "metodologia.html", "privacidad.html", "proceso.html", "decisiones.html",
                     "modelos.html", "glosario.html"]:
            html = (config.DOCS_DIR / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertIn('<meta name="robots" content="noindex, nofollow">', html)
                self.assertIn('<div class="dev-banner">', html)
                self.assertIn("Sitio en desarrollo", html)
                self.assertLess(html.index('class="dev-banner"'), html.index('class="site-header"'))
        css = (config.DOCS_DIR / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn(".dev-banner", css)

    def test_robots_sitemap_y_favicon(self):
        robots = (config.DOCS_DIR / "robots.txt").read_text(encoding="utf-8")
        sitemap = (config.DOCS_DIR / "sitemap.xml").read_text(encoding="utf-8")
        favicon = (config.DOCS_DIR / "assets" / "favicon.svg").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://pachidragon.github.io/analisis-encuesta/sitemap.xml", robots)
        self.assertIn("<loc>https://pachidragon.github.io/analisis-encuesta/</loc>", sitemap)
        self.assertIn("explorador.html", sitemap)
        self.assertIn("<svg", favicon)

    def test_accesibilidad_css(self):
        css = (config.DOCS_DIR / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn(".skip-link:focus", css)
        self.assertIn("prefers-reduced-motion: reduce", css)
        self.assertIn(":focus-visible", css)
        self.assertIn('scope="row"', self.datasets)
        self.assertIn('scope="col"', self.datasets)


if __name__ == "__main__":
    unittest.main()
