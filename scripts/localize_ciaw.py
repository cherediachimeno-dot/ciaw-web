#!/usr/bin/env python3
"""Build the multilingual site from scripts/templates and locales/translations.json.
Run python scripts/localize_ciaw.py before committing the generated HTML and assets.
"""
import json
import re
from pathlib import Path
from html import unescape
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
TRANSLATIONS = json.loads((ROOT / 'locales/translations.json').read_text('utf-8'))
PAGE_NAMES = {
    'index.html': {'es': 'es.html', 'ca': 'ca.html'},
    'game-studies.html': {'es': 'game-studies-es.html', 'ca': 'game-studies-ca.html'},
    'research.html': {'es': 'research-es.html', 'ca': 'research-ca.html'},
    'resources.html': {'es': 'resources-es.html', 'ca': 'resources-ca.html'},
    'privacy.html': {'es': 'privacy-es.html', 'ca': 'privacy-ca.html'},
}
TITLES = {
    'index.html': ('CIAW | Center for Innovation in Ancient Worlds', 'CIAW | Center for Innovation in Ancient Worlds'),
    'game-studies.html': ('Game Studies y Antigüedad | CIAW', 'Game Studies i Antiguitat | CIAW'),
    'research.html': ('Investigación y publicaciones | CIAW', 'Recerca i publicacions | CIAW'),
    'resources.html': ('Recursos docentes | CIAW', 'Recursos docents | CIAW'),
    'privacy.html': ('Privacidad e información sobre la web | CIAW', 'Privacitat i informació sobre el web | CIAW'),
}
DESCRIPTIONS = {
    'index.html': (
        'CIAW es una iniciativa académica independiente con sede en Cataluña que impulsa la investigación sobre la Antigüedad, las publicaciones de acceso abierto, los Game Studies y la docencia inclusiva.',
        'El CIAW és una iniciativa acadèmica independent amb seu a Catalunya que impulsa la recerca sobre l’Antiguitat, les publicacions en accés obert, els Game Studies i la docència inclusiva.',
    ),
    'game-studies.html': (
        'Cómo estudia CIAW la representación del pasado en los videojuegos: autoridad histórica, simulación, recepción clásica y memoria cultural.',
        'Com estudia el CIAW la representació del passat en els videojocs: autoritat històrica, simulació, recepció clàssica i memòria cultural.',
    ),
    'research.html': (
        'Investigaciones, publicaciones y proyectos docentes vinculados a CIAW y sus colaboradores.',
        'Recerques, publicacions i projectes docents vinculats al CIAW i als seus col·laboradors.',
    ),
    'resources.html': (
        'Infografías docentes abiertas de CIAW sobre enseñanza inclusiva, Historia Antigua y alfabetización crítica en IA.',
        'Infografies docents obertes del CIAW sobre docència inclusiva, Història Antiga i alfabetització crítica en IA.',
    ),
    'privacy.html': (
        'Información sobre privacidad, servicios externos y contacto en la web de CIAW.',
        'Informació sobre privacitat, serveis externs i contacte al web del CIAW.',
    ),
}
ALT = {
    'en': {},
    'es': {
        'Open navigation menu': 'Abrir el menú de navegación',
        'Close navigation menu': 'Cerrar el menú de navegación',
        'Main navigation': 'Navegación principal',
        'On this page': 'En esta página',
        'CIAW — Back to top': 'CIAW — Volver arriba',
        'CIAW home': 'Inicio de CIAW',
        'A preview of CIAW\'s inclusive teaching infographics': 'Vista previa de las infografías docentes inclusivas de CIAW',
        'Explore CIAW teaching resources': 'Explorar los recursos docentes de CIAW',
        'Explore CIAW\'s Game Studies research area': 'Explorar la línea de Game Studies de CIAW',
        'Panoramic Playing Antiquity artwork featuring historical and fantasy game worlds': 'Ilustración panorámica de Playing Antiquity con mundos de videojuegos históricos y fantásticos',
        'Original artwork by Arturo Galindo García: an ancient-style helmet made from contrasting golden, pale pink and blue sections, against delicate circular geometric patterns': 'Ilustración original de Arturo Galindo García: casco de inspiración antigua formado por secciones doradas, rosas y azules sobre motivos geométricos',
        'See the original illustration in AI & Antiquity': 'Ver la ilustración original en AI & Antiquity',
        'Open the original seminar poster': 'Abrir el cartel original de las jornadas',
        'Poster for the 24 November 2026 seminar on Antiquity, the far right and social networks': 'Cartel de las jornadas del 24 de noviembre de 2026 sobre Antigüedad, extrema derecha y redes sociales',
        'Read AI & Antiquity volume 2 issue 2': 'Leer AI & Antiquity, volumen 2, número 2',
        'Events & Resources': 'Actividades y recursos',
        'Language': 'Idioma',
        'English version': 'Versión inglesa',
        'Areas of work': 'Ámbitos de trabajo',
        'Three key areas': 'Tres áreas principales',
        'Journal publication details': 'Información de la revista',
        'Explore CIAW\'s neurodiversity and inclusive teaching work': 'Explorar el trabajo de CIAW sobre neurodiversidad y docencia inclusiva',
        'Cover of AI & Antiquity, Volume 2, Issue 2 (2026), showing a stylised ancient helmet composition': 'Cubierta de AI & Antiquity, volumen 2, número 2 (2026), con una composición de casco de inspiración antigua',
        'Artwork by Arturo Galindo García: an ancient-style helmet made from contrasting golden, pale pink and blue sections, against delicate circular geometric patterns': 'Ilustración de Arturo Galindo García: casco de inspiración antigua con elementos dorados, rosas y azules sobre motivos geométricos circulares',
        'Playing Antiquity panoramic composition evoking historical and fantasy strategy and role-playing video games': 'Panorama de Playing Antiquity con referencias a videojuegos históricos y fantásticos de estrategia y rol',
        'Playing Antiquity confirmed publication information': 'Datos editoriales de Playing Antiquity',
        'Academic collaboration': 'Colaboración académica',
        'Teaching infographic about flipped learning and AI-supported classroom practice': 'Infografía docente sobre aula invertida y prácticas de clase apoyadas en IA',
        'Teaching infographic about overlooked historical experiences and cognitive diversity': 'Infografía docente sobre experiencias históricas marginadas y diversidad cognitiva',
        'Teaching infographic on verifying AI-generated historical information': 'Infografía docente sobre la verificación de información histórica generada por IA',

    },
    'ca': {
        'Open navigation menu': 'Obrir el menú de navegació',
        'Close navigation menu': 'Tancar el menú de navegació',
        'Main navigation': 'Navegació principal',
        'On this page': 'En aquesta pàgina',
        'CIAW — Back to top': 'CIAW — Tornar a dalt',
        'CIAW home': 'Inici del CIAW',
        'A preview of CIAW\'s inclusive teaching infographics': 'Vista prèvia de les infografies docents inclusives del CIAW',
        'Explore CIAW teaching resources': 'Explorar els recursos docents del CIAW',
        'Explore CIAW\'s Game Studies research area': 'Explorar la línia de Game Studies del CIAW',
        'Panoramic Playing Antiquity artwork featuring historical and fantasy game worlds': 'Il·lustració panoràmica de Playing Antiquity amb mons de videojocs històrics i fantàstics',
        'Original artwork by Arturo Galindo García: an ancient-style helmet made from contrasting golden, pale pink and blue sections, against delicate circular geometric patterns': 'Il·lustració original d’Arturo Galindo García: casc d’inspiració antiga format per seccions daurades, roses i blaves sobre motius geomètrics',
        'See the original illustration in AI & Antiquity': 'Consulta la il·lustració original a AI & Antiquity',
        'Open the original seminar poster': 'Obrir el cartell original de les jornades',
        'Poster for the 24 November 2026 seminar on Antiquity, the far right and social networks': 'Cartell de les jornades del 24 de novembre de 2026 sobre Antiguitat, extrema dreta i xarxes socials',
        'Read AI & Antiquity volume 2 issue 2': 'Llegir AI & Antiquity, volum 2, número 2',
        'Events & Resources': 'Activitats i recursos',
        'Language': 'Llengua',
        'English version': 'Versió anglesa',
        'Areas of work': 'Àmbits de treball',
        'Three key areas': 'Tres àrees principals',
        'Journal publication details': 'Informació de la revista',
        'Explore CIAW\'s neurodiversity and inclusive teaching work': 'Consultar els treballs del CIAW sobre neurodiversitat i docència inclusiva',
        'Cover of AI & Antiquity, Volume 2, Issue 2 (2026), showing a stylised ancient helmet composition': 'Coberta d’AI & Antiquity, volum 2, número 2 (2026), amb una composició de casc d’inspiració antiga',
        'Artwork by Arturo Galindo García: an ancient-style helmet made from contrasting golden, pale pink and blue sections, against delicate circular geometric patterns': 'Il·lustració d’Arturo Galindo García: casc d’inspiració antiga amb elements daurats, rosats i blaus sobre motius geomètrics circulars',
        'Playing Antiquity panoramic composition evoking historical and fantasy strategy and role-playing video games': 'Panorama de Playing Antiquity amb referències a videojocs històrics i fantàstics d’estratègia i rol',
        'Playing Antiquity confirmed publication information': 'Dades editorials de Playing Antiquity',
        'Academic collaboration': 'Col·laboració acadèmica',
        'Teaching infographic about flipped learning and AI-supported classroom practice': 'Infografia docent sobre aula invertida i pràctiques docents amb suport d’IA',
        'Teaching infographic about overlooked historical experiences and cognitive diversity': 'Infografia docent sobre experiències històriques marginades i diversitat cognitiva',
        'Teaching infographic on verifying AI-generated historical information': 'Infografia docent sobre la verificació d’informació històrica generada per IA',

    },
}
BLOB = {}
SCRIPT_STYLE = re.compile(r'(<(?:script|style|title)\b[^>]*>)(.*?)(</(?:script|style|title)>)', re.I | re.S)
TEXT_NODE = re.compile(r'(?<=>)([^<>]+)(?=<)')
TRANSLATABLE_ATTRIBUTE = re.compile(r'(\s(?:alt|aria-label|title|placeholder)=)(["\'])(.*?)\2', re.I | re.S)
PRESERVED = {
    'AI &amp; Antiquity', 'Game Studies', 'EN', 'CA', 'ES', '☰', 'EN ·', 'Català', '·',
    'Center for Innovation in', 'Ancient Worlds', 'The Center for Innovation in Ancient Worlds (CIAW)',
    'Playing Antiquity', '↗', '↘', 'Antiguitat, extrema dreta i xarxes socials',
    'L’Antiguitat al món actual II · UAB, 10.30–13.15 h',
    'ISSN 3081-4553', '01', '02', '03', '04', '24', '06', '2026', '⌄',
    'Arturo Galindo García', '(2026) ·', 'Same Standards, Different Pathways',
    'Isaías Arrayás Morales &amp; Carlos Heredia Chimeno ·',
    'Isaías Arrayás Morales &amp; Carlos Heredia Chimeno,',
    'Carlos Heredia Chimeno,',
    'Forgotten Voices in Antiquity', 'Universitat Autònoma de Barcelona (UAB)',
    'Universidad Europea de Madrid', 'CH', 'IA', 'SS', 'M', 'Montserrat Catà Lladó', 'Miquel Andraca Vilar', 'Research Associate', 'Sílvia Swan',
    'Carlos Heredia Chimeno', 'Isaías Arrayás Morales', 'ORCID ↗',
    '24 November 2026 · 10.30–13.15 h',
    'Sala de Graus · Facultat de Filosofia i Lletres (UAB)', 'UOC · UAB · CIAW',
    '10.30–10.45', '10.45–11.25', '11.25–12.05', '12.05–12.45', '12.45–13.15',
    'Presentació de les jornades', 'Carlos Heredia i Marc Mendoza (UAB)',
    'De Roma al', 'feed', ': com l’extrema dreta resignifica l’Antiguitat a les xarxes socials',
    'Laura Pérez Altabe (UPF)', 'Apropiaciones de la Antigüedad en el contexto actual de auge de las ultraderechas y de la IA generativa',
    'Oskar Aguado (EHU)', 'Iosephus Maria ad portas',
    ': l’extrema dreta catalana més enllà d’Ítaca', 'Marc Mendoza (UAB)', 'Debat final',
    'Journal of Classics Teaching', 'Archeion', 'ciaw.es', 'carlos.heredia@uab.cat',
    '.', ').', 'View original ↗', '© CIAW · Independent academic initiative based in Catalonia, Spain',
    'AI &amp; Antiquity →', 'Playing Antiquity ↓',
    'Video Games, Teaching and Historical Knowledge.',
    'Visit the journal ↗', 'Issue archive ↗',
    'Centre for Innovation in Ancient Worlds',
    'CIAW | Center for Innovation in Ancient Worlds',
    'CIAW · Center for Innovation in Ancient Worlds',
}
# A final small set of UI translations that also occurs in child pages.
SUPPLEMENT = {
    'es': {
        'Visit the journal ↗': 'Visitar la revista ↗',
        'Issue archive ↗': 'Archivo de números ↗',
        'Video Games, Teaching and Historical Knowledge.': 'Videojuegos, docencia y conocimiento histórico.',
        'Debat final': 'Debate final',
        'Playing Antiquity ↓': 'Playing Antiquity ↓',
        '← Return to CIAW': '← Volver a CIAW',
    },
    'ca': {
        'Visit the journal ↗': 'Visitar la revista ↗',
        'Issue archive ↗': 'Arxiu de números ↗',
        'Video Games, Teaching and Historical Knowledge.': 'Videojocs, docència i coneixement històric.',
        'Debat final': 'Debat final',
        'Playing Antiquity ↓': 'Playing Antiquity ↓',
        '← Return to CIAW': '← Tornar al CIAW',
    },
}


def full_dictionary(lang):
    return {**TRANSLATIONS[lang], **SUPPLEMENT[lang]}


def translate_body(source: str, translations: dict) -> tuple[str, list[str]]:
    placeholders = []
    def protect(match):
        token = f'__CIAW_SCRIPT_STYLE_{len(placeholders)}__'
        placeholders.append(match.group(2))
        return match.group(1) + token + match.group(3)
    html = SCRIPT_STYLE.sub(protect, source)
    missing = set()
    def translate_node(match):
        string = match.group(1)
        before = string[:len(string) - len(string.lstrip())]
        after = string[len(string.rstrip()):]
        content = string.strip()
        if not content or content.startswith('__CIAW_SCRIPT_STYLE_'):
            return match.group(0)
        key = re.sub(r'\s+', ' ', content)
        value = translations.get(key)
        if value is None:
            if key not in PRESERVED and not key.isnumeric():
                missing.add(key)
            return match.group(0)
        return before + value + after
    html = TEXT_NODE.sub(translate_node, html)
    for i, blob in enumerate(placeholders):
        html = html.replace(f'__CIAW_SCRIPT_STYLE_{i}__', blob)
    return html, sorted(missing)


def replace_local_links(html, lang, page):
    """Preserve the equivalent target page when switching languages."""
    for src, destinations in PAGE_NAMES.items():
        html = html.replace('href="' + src + '"', 'href="' + destinations[lang] + '"')
        html = html.replace('href="' + src + '#', 'href="' + destinations[lang] + '#')

    # The original English page often uses a static EN current-language element.
    english_target = page
    html = html.replace('<span class="current" aria-label="English version">EN</span>',
                        '<a href="' + english_target + '" lang="en">EN</a>')
    html = html.replace('<span aria-current="page">EN</span>',
                        '<a href="' + english_target + '" lang="en">EN</a>')
    html = html.replace('EN · <a href="ca.html"',
                        '<a href="' + english_target + '" lang="en">EN</a> · <a href="ca.html"')
    html = html.replace('<span>EN</span> · <a href="ca.html"',
                        '<a href="' + english_target + '" lang="en">EN</a> · <a href="ca.html"')

    # Language switching within a subject page points to the equivalent page,
    # not to the other language's homepage.
    for other in ('ca', 'es'):
        target = PAGE_NAMES[page][other]
        if target != other + '.html':
            html = html.replace('href="' + other + '.html" lang="' + other + '"',
                                'href="' + target + '" lang="' + other + '"')
    active_href = PAGE_NAMES[page][lang]
    active = '<a href="' + active_href + '" lang="' + lang + '">' + lang.upper() + '</a>'
    html = html.replace(active, '<span aria-current="page">' + lang.upper() + '</span>')
    # The older homepage mobile menu uses the full language names.
    active_mobile = '<a href="' + active_href + '" lang="' + lang + '">' + ('Català' if lang=='ca' else 'Castellano') + '</a>'
    html = html.replace(active_mobile, '<span aria-current="page">' + ('Català' if lang=='ca' else 'Castellano') + '</span>')
    return html

def translate_attributes(html, lang):
    attrs = ALT[lang]
    def sub(m):
        original = unescape(m.group(3))
        translated = attrs.get(original)
        if translated is None:
            return m.group(0)
        import html as esc
        return m.group(1) + m.group(2) + esc.escape(translated, quote=True) + m.group(2)
    return TRANSLATABLE_ATTRIBUTE.sub(sub, html)


def localize(source, page, lang):
    translations = full_dictionary(lang)
    html, missing = translate_body(source, translations)
    if missing:
        raise ValueError(f'{page} [{lang}] has {len(missing)} untranslated visible strings:\n' + '\n'.join(missing))
    if page == 'index.html':
        # Proper names remain unchanged, but doctoral titles agree with each person's gender.
        miquel_card = re.compile(r'(<h4>Miquel Andraca Vilar</h4>\s*<p class="person-role">Research Associate</p>\s*<p class="person-affiliation">)Doctoranda( · Universitat Autònoma de Barcelona</p>)')
        html, count = miquel_card.subn(lambda m: m.group(1) + ('Doctorando' if lang == 'es' else 'Doctorand') + m.group(2), html)
        if count != 1:
            raise AssertionError(f'Expected one Miquel Andraca Vilar associate card for {lang}; found {count}')
    html = translate_attributes(html, lang)
    if lang == 'ca':
        # Catalan elisions remain attached to an italicised or linked proper name.
        html = re.sub(r"(?<=d’)\s+(?=<(?:em|strong|a)\b)", "", html)
    html = replace_local_links(html, lang, page)
    html = html.replace('<html lang="en">', '<html lang="' + lang + '">', 1)
    # Localised metadata and discoverable alternate versions.
    html = re.sub(r'(<title>).*?(</title>)', lambda m:m.group(1) + TITLES[page][lang=='ca'] + m.group(2), html, count=1, flags=re.S)
    import html as escape_html
    desc = escape_html.escape(DESCRIPTIONS[page][lang=='ca'], quote=True)
    html = re.sub(r'(<meta name="description" content=")[^"]*("/>)', lambda m:m.group(1) + desc + m.group(2), html, count=1)
    destination = PAGE_NAMES[page][lang]
    html = re.sub(r'(<link rel="canonical" href=")[^"]*("/>)',lambda m:m.group(1)+'https://ciaw.es/'+destination+m.group(2), html,count=1)
    if page == 'index.html':
        # Homepage social URLs, otherwise the EN and ES shares duplicate.
        html = html.replace('property="og:url" content="https://ciaw.es/"',
                            'property="og:url" content="https://ciaw.es/'+destination+'"')
        html = html.replace('property="og:title" content="CIAW | Center for Innovation in Ancient Worlds"',
                            'property="og:title" content="'+TITLES[page][lang=='ca']+'"')
    elif page == 'game-studies.html':
        html = html.replace('property="og:url" content="https://ciaw.es/game-studies.html"',
                            'property="og:url" content="https://ciaw.es/'+destination+'"')
    # Keep translated social sharing previews consistent with the visible language.
    html = re.sub(r'(<meta property="og:description" content=")[^"]*("/>)',
                  lambda m: m.group(1)+desc+m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:title" content=")[^"]*("/>)',
                  lambda m: m.group(1)+escape_html.escape(TITLES[page][lang=='ca'],quote=True)+m.group(2),
                  html, count=1)
    if True:
        opens, closes = ('Open navigation menu', 'Close navigation menu')
        html = html.replace("'"+opens+"'", "'"+ALT[lang][opens]+"'")
        html = html.replace("'"+closes+"'", "'"+ALT[lang][closes]+"'")
    # Hreflang for all five types of page, so translators and search engines see parity.
    en = 'https://ciaw.es/' if page=='index.html' else 'https://ciaw.es/'+page
    ca = 'https://ciaw.es/'+PAGE_NAMES[page]['ca']
    es = 'https://ciaw.es/'+PAGE_NAMES[page]['es']
    hreflang = ('\n<link rel="alternate" hreflang="en" href="'+en+'"/>'
                '\n<link rel="alternate" hreflang="ca" href="'+ca+'"/>'
                '\n<link rel="alternate" hreflang="es" href="'+es+'"/>')
    html = re.sub(r'<link rel="alternate" hreflang="(?:en|es|ca|x-default)"[^>]*>\s*', '', html)
    html = html.replace('</head>', hreflang+'\n</head>',1)
    return html


def structure_signature(html):
    # No parser rewrite: exactly the same section and image structures.
    sections = re.findall(r'<section\b[^>]*\bid="([^"]+)"', html)
    images = re.findall(r'<img\b', html)
    return sections, len(images), len(re.findall(r'<article\b',html)),len(re.findall(r'<details\b',html))



from html import escape


LANGS = ('en', 'es', 'ca')
EXTRA = ('about','people','neurodiversity','events','collaborate','journal','report')
LABELS = {
 'index':'Home|Inicio|Inici', 'about':'About|El centro|El centre',
 'people':'People|Equipo|Equip','research':'Research|Investigación|Recerca',
 'journal':'AI &amp; Antiquity', 'game-studies':'Game Studies',
 'neurodiversity':'Neurodiversity|Neurodiversidad|Neurodiversitat',
 'events':'Events|Actividades|Activitats','resources':'Resources|Recursos|Recursos',
 'collaborate':'Collaborate|Colabora|Col·labora','privacy':'Privacy|Privacidad|Privacitat',
 'report':'Activity report|Memoria de actividad|Memòria d’activitat',
 'seminar-2026':'Seminar|Seminario|Seminari'}
ANCHORS = {'contact':'collaborate','outputs':'research','teaching-resources':'resources',
           'archeion':'about','game-studies':'game-studies','journal':'journal',
           'about':'about','people':'people','neurodiversity':'neurodiversity','events':'events'}
BASE = 'https://ciaw.es/'

def path(key,lang):
    if key=='index':
        return 'index.html' if lang=='en' else lang+'.html'
    if key=='seminar-2026' and lang!='en':
        return path('events',lang)+'#seminar'
    return ('assets/' if key in EXTRA else '')+key+('' if lang=='en' else '-'+lang)+'.html'

def url(key,lang):
    name=path(key,lang)
    return BASE+('' if name=='index.html' else name)

def shell(key,lang,t,content,source=''):
    label=lambda k:t(LABELS[k])
    title=label(key)+' · CIAW'
    desc=t(DESCS.get(key,'Center for Innovation in Ancient Worlds'))
    if source:
        head=source.split('<head>')[1].split('</head>')[0]
        head=re.sub(r'<link rel="alternate"[^>]*>','',head)
    else:
        head=f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url(key,lang)}"><link rel="icon" href="favicon-32.png">
<link rel="stylesheet" href="assets/home.css">'''
    for prop,value in [('title',re.search('<title>(.*?)</title>',head)[1]),('url',url(key,lang)),
                       ('image',BASE+'assets/ciaw-social.png'),('type','website'),
                       ('description',re.search('name="description" content="([^"]+)',head)[1])]:
        if f'property="og:{prop}"' not in head:
            head+=f'\n<meta property="og:{prop}" content="{value}">'
    if key!='seminar-2026':
        for code in (*LANGS,'x-default'):
            head+=f'\n<link rel="alternate" hreflang="{code}" href="{url(key,code if code in LANGS else "en")}">'
    links=''
    for k in list(LABELS)[1:10]:
        current=' aria-current="page"' if key==k else ''
        links+=f'<a href="{path(k,lang)}"{current}>{label(k)}</a>\n'
    switch=''.join(f'<a lang="{l}" hreflang="{l}" href="{path(key,l)}">{l.upper()}</a>' if l!=lang else f'<strong>{l.upper()}</strong>' for l in LANGS)
    foot=''.join(f'<a href="{path(k,lang)}">{label(k)}</a>' for k in ['about','people','report','events','collaborate','privacy'])
    options=['Larger type|Letra grande|Lletra gran','More line spacing|Más interlineado|Més interlineat',
             'High contrast|Alto contraste|Contrast alt','Reduce motion|Reducir movimiento|Redueix el moviment',
             'Simple view|Vista sencilla|Vista senzilla']
    controls=''.join(f'<label><input type="checkbox" value="{v}"> {t(o)}</label>' for v,o in zip(['large','space','contrast','still','plain'],options))
    reading=t('Reading preferences|Preferencias de lectura|Preferències de lectura')
    html=f'''<!doctype html>
<html lang="{lang}"><head>{head.strip()}
<link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script></head>
<body class="page-{key} {'gs-page' if key=='game-studies' else ('privacy-page' if key=='privacy' else '')}">
<a class="jump" href="#content">{t('Skip to content|Saltar al contenido|Ves al contingut')}</a>
<header class="mast"><div class="rail">
<a href="{path('index',lang)}" class="brand"><img src="assets/ciaw-header-logo.png" alt="CIAW · {label('index')}"></a>
<button id="toggle" aria-expanded="false" aria-controls="sections" hidden>☰ {t('Menu|Menú|Menú')}</button>
<nav id="sections" aria-label="{t('Main menu|Menú principal|Menú principal')}">{links}</nav>
<div class="languages">{switch}</div>
<button id="read" aria-label="{reading}" aria-haspopup="dialog" hidden>Aa</button>
</div></header>
<dialog id="prefs" aria-labelledby="prefs-title"><form method="dialog">
<h2 id="prefs-title">{reading}</h2>{controls}
<p>{t('Saved only in this browser.|Se guardan solo en este navegador.|Es desen només en aquest navegador.')}</p>
<button type="button" id="reset">{t('Reset|Restablecer|Restableix')}</button> <button>{t('Close|Cerrar|Tanca')}</button></form></dialog>
<main id="content" tabindex="-1" class="{'privacy-main' if key=='privacy' else ''}">{content}</main>
<footer class="end"><div><strong>CIAW · Center for Innovation in Ancient Worlds</strong>
<p>{t('Independent academic initiative · Catalonia · Founded in 2025|Iniciativa académica independiente · Cataluña · Fundada en 2025|Iniciativa acadèmica independent · Catalunya · Fundada el 2025')}</p>{foot}</div></footer>
</body></html>'''
    if key in EXTRA:
        html=re.sub(r'((?:href|src)=")(?!https?:|#|mailto:|/)',r'\1../',html)
    return html

DESCS={
 'about':'CIAW, its academic independence and public outreach through Archeion.|CIAW, su independencia académica y la divulgación a través de Archeion.|CIAW, la seva independència acadèmica i la divulgació a través d’Archeion.',
 'people':'The CIAW team and research associates.|Equipo e investigadores colaboradores de CIAW.|Equip i investigadors col·laboradors de CIAW.',
 'neurodiversity':'Inclusive assessment and teaching in Ancient Studies.|Evaluación y docencia inclusivas en Ciencias de la Antigüedad.|Avaluació i docència inclusives en Ciències de l’Antiguitat.',
 'events':'Seminars and programmes in Ancient Studies.|Seminarios y programas de Historia Antigua.|Seminaris i programes d’Història Antiga.',
 'journal':'Diamond open access journal, issues and editorial boards.|Revista de acceso abierto diamante, números y consejos editoriales.|Revista d’accés obert diamant, números i consells editorials.',
 'collaborate':'Propose academic collaborations or contact the journal.|Propón colaboraciones académicas o contacta con la revista.|Proposa col·laboracions acadèmiques o contacta amb la revista.',
 'report':'Selected activities and publications, 2025–2026.|Selección de actividades y publicaciones, 2025–2026.|Selecció d’activitats i publicacions, 2025–2026.'}

def split_home(body,lang,t):
    sections={m[1]:m[0] for m in re.finditer(r'<section id="([^"]+)".*?</section>',body,re.S)}
    hero=re.search(r'<section class="hero".*?</section>',body,re.S)[0]
    def link(k,txt=None):
        return f'<a class="route" href="{path(k,lang)}">{txt or t(LABELS[k])} →</a>'
    def block(heading,copy):
        return f'<div class="feature"><h2>{heading}</h2>{copy}</div>'
    def promote(s):
        return s.replace('<h2','<h1',1).replace('</h2>','</h1>',1)
    def take(name,s):
        return re.search('<div class="'+name+'".*?(?=\\n  <div class="governance-note"|\\n </div>\\s*</section>)',s,re.S)[0]
    people=sections['people']
    boards=take('journal-board-directory',people)
    governance=take('governance-note',people)
    people=people.replace(boards,'').replace(governance,'')
    people=people.replace('<div class="profile-links">','<div class="profile-links"><a href="https://uab.academia.edu/CarlosHerediaChimeno" rel="noopener noreferrer" target="_blank">Academia.edu ↗</a>',1)
    events=sections['events'].replace('event-upcoming','event-archive').replace('<article class="event-entry event-archive','<article id="seminar" class="event-entry event-archive')
    events=re.sub('<span class="event-state" id="seminar-state">.*? · ', '<span class="event-state event-past">'+t('PAST SEMINAR|SEMINARIO CELEBRADO|SEMINARI CELEBRAT')+' · ',events)
    events=events.replace('<h3>'+t('Innovation and Technology in Ancient History Education|Innovación y tecnología en la enseñanza de la Historia Antigua|Innovació i tecnologia en la docència de la Història Antiga')+'</h3>', '<h3>'+t('Second Conference on Innovation and Technology in Ancient History Education|II Congreso de innovación y tecnología en la enseñanza de la Historia Antigua|II Congrés d’innovació i tecnologia en la docència de la Història Antiga')+'</h3>')
    archived=''
    for month,day,year,title,venue in [
        ('APR|ABR|ABR','29','2026','I Jornades de Guerra i Conflicte a l’Antiguitat','UAB'),
        ('MAR|MAR|MAR','05','2026','Online Neurodiversity Symposium|Simposio virtual sobre neurodiversidad|Simposi virtual sobre neurodiversitat','Online|En línea|En línia'),
        ('MAY|MAY|MAI','07–08','2025','First International Conference on Innovation and Technology in Ancient History Education|I Congreso internacional sobre innovación y tecnología en la educación de la Historia Antigua|I Congrés internacional sobre innovació i tecnologia en l’educació de la Història Antiga','UAB')]:
        archived+=f'<article class="event-entry event-past-compact"><div class="event-date"><span>{t(month)}</span><strong>{day}</strong><small>{year}</small></div><div class="event-body"><span class="event-state event-past">{t("HELD|CELEBRADO|CELEBRAT")} · {t(venue)}</span><h3>{t(title)}</h3></div></article>'
    pos=events.rfind('</article>')
    assert pos>=0
    events=events[:pos+len('</article>')]+archived+events[pos+len('</article>'):]
    # Insert the upcoming symposium after archiving the previous seminar.
    hgsa_cards = {
        "en": "<article id=\"hgsa-2027\" class=\"event-entry event-upcoming event-featured\">\n     <div class=\"event-date\"><span>APR</span><strong>13</strong><small>2027</small></div>\n     <div class=\"event-body\">\n      <span class=\"event-state\">UPCOMING SYMPOSIUM · CALL FOR PAPERS OPEN</span>\n      <h3 lang=\"en\">Visions of War and Empire</h3>\n      <p lang=\"en\"><strong>First International Symposium on Historical Game Studies and Antiquity (HGSA 2027)</strong></p>\n      <p>Conflict, imperialism and resistance in historical videogames.</p>\n      <div class=\"event-seminar-feature event-compact\">\n       <a class=\"event-poster-thumb\" href=\"assets/hgsa-2027-cfp-13-april.pdf\" target=\"_blank\" rel=\"noopener noreferrer\">\n        <img src=\"assets/hgsa-2027-poster-13-april.webp\" loading=\"lazy\" decoding=\"async\" width=\"354\" height=\"500\" alt=\"HGSA 2027 Call for Papers poster\"/>\n        <span>View full CFP (PDF) ↗</span>\n       </a>\n       <div class=\"event-seminar-facts\">\n        <p><strong>Date &amp; time</strong><span>13 April 2027 · 09:00–14:00 CEST</span></p>\n        <p><strong>Abstract deadline</strong><span>7 February 2027</span></p>\n        <p><strong>Format</strong><span>Online · English · Free participation and attendance</span></p>\n        <p><strong>Organisers</strong><span>UAB · CIAW · In collaboration with Playing Antiquity – AI &amp; Antiquity</span></p>\n       </div>\n      </div>\n      <p>Proposals in English: abstract (up to 300 words), 3–5 keywords, short bio (up to 100 words), title, name, affiliation (if applicable) and contact details.</p>\n      <a href=\"mailto:carlos.heredia@uab.cat?subject=HGSA%202027%20-%20Abstract%20submission\">Submit your abstract: carlos.heredia@uab.cat</a><br>\n      <a href=\"https://ai-antiquity.org/index.php/ai/events\" target=\"_blank\" rel=\"noopener noreferrer\">Symposium information ↗</a>\n     </div>\n    </article>",
        "es": "<article id=\"hgsa-2027\" class=\"event-entry event-upcoming event-featured\">\n     <div class=\"event-date\"><span>ABR</span><strong>13</strong><small>2027</small></div>\n     <div class=\"event-body\">\n      <span class=\"event-state\">PRÓXIMO SIMPOSIO · CONVOCATORIA ABIERTA</span>\n      <h3 lang=\"en\">Visions of War and Empire</h3>\n      <p lang=\"en\"><strong>First International Symposium on Historical Game Studies and Antiquity (HGSA 2027)</strong></p>\n      <p>Conflicto, imperialismo y resistencia en los videojuegos históricos.</p>\n      <div class=\"event-seminar-feature event-compact\">\n       <a class=\"event-poster-thumb\" href=\"assets/hgsa-2027-cfp-13-april.pdf\" target=\"_blank\" rel=\"noopener noreferrer\">\n        <img src=\"assets/hgsa-2027-poster-13-april.webp\" loading=\"lazy\" decoding=\"async\" width=\"354\" height=\"500\" alt=\"Cartel de la convocatoria HGSA 2027\"/>\n        <span>Ver convocatoria (PDF) ↗</span>\n       </a>\n       <div class=\"event-seminar-facts\">\n        <p><strong>Fecha y hora</strong><span>13 de abril de 2027 · 09:00–14:00 CEST</span></p>\n        <p><strong>Plazo de envío de resúmenes</strong><span>7 de febrero de 2027</span></p>\n        <p><strong>Formato</strong><span>En línea · Inglés · Participación y asistencia gratuitas</span></p>\n        <p><strong>Organizan</strong><span>UAB · CIAW · En colaboración con Playing Antiquity – AI &amp; Antiquity</span></p>\n       </div>\n      </div>\n      <p>Propuestas en inglés: resumen (máx. 300 palabras), 3–5 palabras clave, breve biografía (máx. 100 palabras), título, nombre, afiliación (si procede) y datos de contacto.</p>\n      <a href=\"mailto:carlos.heredia@uab.cat?subject=HGSA%202027%20-%20Abstract%20submission\">Enviar propuesta: carlos.heredia@uab.cat</a><br>\n      <a href=\"https://ai-antiquity.org/index.php/ai/events\" target=\"_blank\" rel=\"noopener noreferrer\">Información del simposio ↗</a>\n     </div>\n    </article>",
        "ca": "<article id=\"hgsa-2027\" class=\"event-entry event-upcoming event-featured\">\n     <div class=\"event-date\"><span>ABR</span><strong>13</strong><small>2027</small></div>\n     <div class=\"event-body\">\n      <span class=\"event-state\">PROPER SIMPOSI · CONVOCATÒRIA OBERTA</span>\n      <h3 lang=\"en\">Visions of War and Empire</h3>\n      <p lang=\"en\"><strong>First International Symposium on Historical Game Studies and Antiquity (HGSA 2027)</strong></p>\n      <p>Conflicte, imperialisme i resistència en els videojocs històrics.</p>\n      <div class=\"event-seminar-feature event-compact\">\n       <a class=\"event-poster-thumb\" href=\"assets/hgsa-2027-cfp-13-april.pdf\" target=\"_blank\" rel=\"noopener noreferrer\">\n        <img src=\"assets/hgsa-2027-poster-13-april.webp\" loading=\"lazy\" decoding=\"async\" width=\"354\" height=\"500\" alt=\"Cartell de la convocatòria HGSA 2027\"/>\n        <span>Veure convocatòria (PDF) ↗</span>\n       </a>\n       <div class=\"event-seminar-facts\">\n        <p><strong>Data i hora</strong><span>13 d’abril de 2027 · 09:00–14:00 CEST</span></p>\n        <p><strong>Termini de tramesa de resums</strong><span>7 de febrer de 2027</span></p>\n        <p><strong>Format</strong><span>En línia · Anglès · Participació i assistència gratuïtes</span></p>\n        <p><strong>Organitzen</strong><span>UAB · CIAW · En col·laboració amb Playing Antiquity – AI &amp; Antiquity</span></p>\n       </div>\n      </div>\n      <p>Propostes en anglès: resum (màx. 300 paraules), 3–5 paraules clau, breu biografia (màx. 100 paraules), títol, nom, afiliació (si escau) i dades de contacte.</p>\n      <a href=\"mailto:carlos.heredia@uab.cat?subject=HGSA%202027%20-%20Abstract%20submission\">Enviar proposta: carlos.heredia@uab.cat</a><br>\n      <a href=\"https://ai-antiquity.org/index.php/ai/events\" target=\"_blank\" rel=\"noopener noreferrer\">Informació del simposi ↗</a>\n     </div>\n    </article>"
    }
    event_list_marker = '<div class="event-list">'
    assert events.count(event_list_marker) == 1
    events = events.replace(event_list_marker, event_list_marker + '\n' + hgsa_cards[lang], 1)
    highlights=re.sub(r'<a class="highlight-tile" href="#events">.*?</a>',f'''<a class="highlight-tile" href="{path('resources',lang)}">
<span class="highlight-tag">{t('OPEN RESOURCES|RECURSOS ABIERTOS|RECURSOS OBERTS')}</span>
<strong>{t('Three teaching guides|Tres guías docentes|Tres guies docents')}</strong>
<span>{t('Inclusion, evidence and AI literacy|Inclusión, fuentes y uso crítico de la IA|Inclusió, fonts i ús crític de la IA')}</span><span class="highlight-arrow" aria-hidden="true">→</span></a>''',sections['highlights'],flags=re.S)
    for k in ['research','game-studies']:
        hero=hero.replace('<div><strong>',f'<a class="hero-pillar" href="{path(k,lang)}"><strong>',1).replace('</span></div>','</span></a>',1)
    stats=block(t('CIAW at a glance|CIAW en cifras|CIAW en xifres'),'<div class="facts">'+''.join(
        f'<a href="{path(k,lang)}"><b>{n}</b>{t(c)}</a>' for k,n,c in [
        ('people',5,'Team members and associates|Miembros y colaboradores|Membres i col·laboradors'),
        ('journal',15,'Editorial board members|Miembros del consejo editorial|Membres del consell editorial'),
        ('journal',19,'Advisory board members|Miembros del consejo asesor|Membres del consell assessor'),
        ('research',6,'Selected publications|Publicaciones seleccionadas|Publicacions seleccionades'),
        ('neurodiversity',1,'Teaching innovation project|Proyecto de innovación docente|Projecte d’innovació docent'),
        ('report',1,'Good teaching practice recognition|Reconocimiento de buenas prácticas docentes|Reconeixement de bones pràctiques docents'),
        ('events',5,'Archived events|Actividades archivadas|Activitats arxivades')])+'</div>'+link('report','2025–2026 · '+t(LABELS['report'])))
    neuro=block(t('One assessment, several ways to respond|Una evaluación, varias formas de responder|Una avaluació, diverses maneres de respondre'),
        '<p>'+t('In Forgotten Voices in Antiquity (GI517492), the teaching framework evolved towards flexible pathways open to everyone. Try this exercise with a Roman inscription.|En Forgotten Voices in Antiquity (GI517492), el modelo docente evolucionó hacia itinerarios flexibles abiertos a todo el alumnado. Prueba esta actividad con una inscripción romana.|A Forgotten Voices in Antiquity (GI517492), el model docent va evolucionar cap a itineraris flexibles oberts a tot l’alumnat. Prova aquesta activitat amb una inscripció romana.')+'</p><ol>'+
        ''.join('<li>'+t(s)+'</li>' for s in [
        'Identify who commissioned the inscription and whose voice is missing.|Identifica quién encargó la inscripción y qué voces faltan.|Identifica qui va encarregar la inscripció i quines veus hi falten.',
        'Choose an annotated transcription or an audio commentary with a bibliography.|Elige entre una transcripción anotada y un comentario de audio con bibliografía.|Tria entre una transcripció anotada i un comentari d’àudio amb bibliografia.',
        'Use the same criteria for both formats. Assess context, textual evidence and the limits of interpretation.|Aplica los mismos criterios en ambos formatos. Valora el contexto, las pruebas textuales y los límites de la interpretación.|Aplica els mateixos criteris en tots dos formats. Valora el context, les proves textuals i els límits de la interpretació.'])+'</ol>'+link('research')+link('collaborate'))
    report='<div class="feature"><h1>'+t(LABELS['report'])+' · 2025–2026</h1><p>'+t('Selected milestones since CIAW was founded in Catalonia in 2025.|Hitos desde la fundación de CIAW en Cataluña en 2025.|Fites des de la fundació de CIAW a Catalunya el 2025.')+'</p>'
    for when,k,txt in [
        ('07–08.05.25','events','First International Conference on Innovation and Technology in Ancient History Education · UAB'),
        ('09.2025–08.2026','research',t('Forgotten Voices in Antiquity · UAB Teaching Innovation Project (GI517492)|Voces olvidadas en la Antigüedad · Proyecto de innovación docente UAB (GI517492)|Veus oblidades a l’Antiguitat · Projecte d’innovació docent UAB (GI517492)')),
        ('05.03.26','events',t('Online Neurodiversity Symposium|Simposio virtual sobre neurodiversidad|Simposi virtual sobre neurodiversitat')),
        ('29.04.26','events','I Jornades de Guerra i Conflicte a l’Antiguitat · UAB'),
        ('06.05.26','events',t('Second Conference on Innovation and Technology in Ancient History Education|II Congreso de innovación y tecnología en la enseñanza de la Historia Antigua|II Congrés d’innovació i tecnologia en la docència de la Història Antiga')),
        ('02.08.26','resources','CIAW Teaching Infographics · Zenodo'),
        ('22.09.26','journal','AI &amp; Antiquity 2.2 · Neurodiversity and Antiquity'),
        ('24.11.26','events','Antiguitat, extrema dreta i xarxes socials'),
        ('09.2026–2028','neurodiversity',t('UAB Recognition of Good Teaching Practice|Reconocimiento de buenas prácticas docentes UAB|Reconeixement de bones pràctiques docents UAB')+' · Inclusive Ancient History in the Age of AI: Marginalized Voices, Neurodiversity, and Cognitive Accessibility')]:
        report+=f'<div class="milestone"><strong>{when}</strong>{link(k,txt)}</div>'
    report+='</div>'
    return {'index':hero.replace('↓','→')+highlights+sections['priorities']+sections['outputs']+stats,
        'about':promote(sections['about'])+'<div class="container">'+governance+'</div>'+sections['archeion']+stats,
        'people':promote(people)+block('AI &amp; Antiquity',link('journal',t('Editorial and advisory boards|Consejos editorial y asesor|Consells editorial i assessor'))),
        'journal':promote(sections['journal'])+sections['game-studies']+'<div class="container boards">'+boards.replace('<h3','<h2').replace('</h3>','</h2>').replace('<h4','<h3').replace('</h4>','</h3>')+'</div>',
        'neurodiversity':promote(sections['neurodiversity'])+neuro+sections['teaching-resources'],
        'events':promote(events),'collaborate':promote(sections['contact']),'report':report}


GAMES=[
('Civilization VII','Empire|Imperio|Imperi','Which rewards encourage a player governing Rome to expand? Compare them with Roman justifications for war.|¿Qué recompensas incentivan la expansión al gobernar Roma? Compáralas con las justificaciones romanas de la guerra.|Quines recompenses incentiven l’expansió en governar Roma? Compara-les amb les justificacions romanes de la guerra.'),
('Age of Empires II','Economy|Economía|Economia','What is lost when tribute becomes a transfer of resources? Compare an in-game exchange with an Athenian tribute list.|¿Qué se pierde al convertir el tributo en una transferencia de recursos? Compara un intercambio del juego con una lista tributaria ateniense.|Què es perd en convertir el tribut en una transferència de recursos? Compara un intercanvi del joc amb una llista tributària atenesa.'),
('Pompeii: The Legacy','Cities|Ciudades|Ciutats','Who can decide what to rebuild after the eruption of AD 79? Identify where the reconstruction departs from the archaeological record.|¿Quién decide qué se reconstruye tras la erupción del 79 d. C.? Identifica dónde se aparta la reconstrucción del registro arqueológico.|Qui decideix què es reconstrueix després de l’erupció del 79 dC? Identifica on s’allunya la reconstrucció del registre arqueològic.'),
('World of Warcraft','Memory|Memoria|Memòria','How do ruins and quest texts establish a chronology for an invented world?|¿Cómo construyen las ruinas y los textos de las misiones la cronología de un mundo inventado?|Com construeixen les ruïnes i els textos de les missions la cronologia d’un món inventat?'),
('Ragnarok Online','Memory|Memoria|Memòria','How does the contrast between a living city and a ruined settlement invite players to imagine the past?|¿Cómo invita el contraste entre una ciudad habitada y un asentamiento en ruinas a imaginar el pasado?|Com convida el contrast entre una ciutat habitada i un assentament en ruïnes a imaginar el passat?')]

GUIDES=[
'The original diagram pairs a structured route (short forms, checklists and planning prompts) with a creative route (audio, posters or diaries). Both require historical evidence and feedback. In the revised framework, everyone can choose either route regardless of diagnosis.|El esquema original combina una vía estructurada (formularios breves, listas de control y pautas de planificación) y otra creativa (audios, pósteres o diarios). Ambas exigen pruebas históricas y retroalimentación. En el modelo revisado, cada estudiante elige con independencia del diagnóstico.|L’esquema original combina una via estructurada (formularis breus, llistes de control i pautes de planificació) i una de creativa (àudios, pòsters o diaris). Totes dues exigeixen proves històriques i retorn docent. En el model revisat, cada estudiant tria independentment del diagnòstic.',
'Start with a historical perspective missing from the usual narrative. Ask students to examine an AI-generated portrayal, identify modern assumptions and compare claims against primary sources. Record prompts, corrections and evidence. Offer flexible formats and assess reasoning.|Parte de una perspectiva histórica ausente del relato habitual. Pide al alumnado que examine una recreación generada por IA, identifique supuestos modernos y contraste las afirmaciones con fuentes primarias. Documenta instrucciones, correcciones y pruebas. Ofrece formatos flexibles y evalúa la argumentación.|Parteix d’una perspectiva històrica absent del relat habitual. Demana a l’alumnat que examini una recreació generada per IA, identifiqui supòsits moderns i contrasti les afirmacions amb fonts primàries. Documenta instruccions, correccions i proves. Ofereix formats flexibles i avalua l’argumentació.',
'A plausible citation may be invented. Locate the publication, check the passage in context and document discrepancies. Practise on low-stakes examples. Distinguish mistakes from deliberate fraud, review the evidence and allow a response before drawing conclusions.|Una cita verosímil puede ser inventada. Localiza la publicación, comprueba el pasaje en contexto y documenta las discrepancias. Practica con ejemplos sin repercusión en la nota. Distingue el error del fraude deliberado, revisa las pruebas y permite una respuesta antes de sacar conclusiones.|Una citació versemblant pot ser inventada. Localitza la publicació, comprova el passatge en context i documenta les discrepàncies. Practica amb exemples sense repercussió en la nota. Distingeix l’error del frau deliberat, revisa les proves i permet una resposta abans de treure conclusions.']

RECORDS=[
('Same Standards, Different Pathways: Forgotten Voices, Neurodiversity, and Critical AI Literacy in Ancient History Teaching','Arrayás Morales, Isaías and Heredia Chimeno, Carlos','AI & Antiquity','10.64946/aiantiquity.v2i2.005'),
('Flipped learning and AI-supported itineraries for neurodivergent learners: a case study in ancient history','Heredia Chimeno, Carlos','Journal of Classics Teaching','10.1017/S2058631026100956'),
('CIAW Teaching Infographics: Inclusive Learning, Critical AI Literacy, and Responsible Knowledge Practices','','Zenodo','10.5281/zenodo.21763472')]

def citation(i):
    title,authors,journal,doi=RECORDS[i]
    names=authors.split(' and ') if authors else []
    fields={'title':'{'+title+'}','year':'2026','doi':doi,'url':'https://doi.org/'+doi}
    if names:
        fields.update(author=authors,journal=journal)
    else:
        fields.update(publisher=journal,editor='{Center for the Innovation in Ancient Worlds} and Heredia Chimeno, Carlos')
    if i==0:
        fields.update(volume='2',number='2',pages='70--94')
    bib='@'+('article' if names else 'misc')+'{ciaw2026'+str(i)+',\n'+',\n'.join('  '+k+' = {'+v.replace('&',r'\&')+'}' for k,v in fields.items())+'\n}\n'
    ris=['TY  - '+('JOUR' if names else 'GEN'),'TI  - '+title,*['AU  - '+n for n in names],('JO' if names else 'PB')+'  - '+journal,'PY  - 2026','DO  - '+doi,'UR  - '+fields['url']]
    if i==2:
        ris+=['ED  - Center for the Innovation in Ancient Worlds','ED  - Heredia Chimeno, Carlos']
    if i==0:
        ris+=['VL  - 2','IS  - 2','SP  - 70','EP  - 94']
    links=''
    for ext,record,label in [('bib',bib,'BibTeX'),('ris','\n'.join(ris+['ER  - ','']),'RIS')]:
        file=f'assets/ciaw-2026-{i+1}.{ext}'
        (ROOT/file).write_text(record,encoding='utf-8')
        links+=f'<a download href="{file}" aria-label="{label} · {escape(title)}">{label} ↓</a>'
    return '<div class="exports">'+links+'</div>'

def filters(t,keys):
    return '<div class="filters" hidden>'+''.join(f'<label>{t(k)}<select><option value="">{t("All|Todo|Tot")}</option></select></label>' for k in keys)+f'<button type="button">{t("Reset|Restablecer|Restableix")}</button><output aria-live="polite"></output></div>'

def enhance(k,body,t):
    if k=='research':
        controls=filters(t,['Year|Año|Any','Author or editor|Autoría o edición|Autoria o edició','Area|Área|Àmbit','Type|Tipo|Tipus','Access|Acceso|Accés'])
        cards=re.findall('<article .*?</article>',body,re.S)
        for i,card in enumerate(cards):
            authors=['Isaías Arrayás Morales;Carlos Heredia Chimeno','Carlos Heredia Chimeno','CIAW;Carlos Heredia Chimeno'][i]
            areas=t('Neurodiversity|Neurodiversidad|Neurodiversitat')+';'+t('AI literacy|Alfabetización en IA|Alfabetització en IA')
            kind=t('Article|Artículo|Article' if i<2 else 'Teaching materials|Material docente|Material docent')
            access=t('Open|Abierto|Obert')
            data=f'2026|{authors}|{areas}|{kind}|{access}'
            revised=card.replace('<article ',f'<article data-tags="{data}" ').replace('</article>',f'<p class="doi">DOI · {RECORDS[i][3]}</p>'+citation(i)+'</article>')
            body=body.replace(card,revised)
        body=body.replace('<div class="grid">',f'<h2>{t("Publications and materials|Publicaciones y materiales|Publicacions i materials")}</h2>'+controls+'<div class="grid">')
        extra_cards = "<article data-tags=\"2026|Isaías Arrayás Morales;Carlos Heredia Chimeno|Neurodiversity;AI literacy|Book chapter|Open\" class=\"card\"><span class=\"meta\">BOOK CHAPTER · UNIVERSITAT AUTÒNOMA DE BARCELONA · 2026</span><h3>Rethinking Ancient History: Forgotten Voices, Inclusive Teaching and Artificial Intelligence</h3><p>Isaías Arrayás Morales &amp; Carlos Heredia Chimeno.</p><p>This chapter presents the project <em>Forgotten Voices in Antiquity</em>, which reimagines Ancient History teaching by bringing traditionally marginalized groups, including women, children, enslaved people, foreigners, and other underrepresented communities, into the centre of historical analysis.</p><p>Through the critical use of Artificial Intelligence, students learn to identify biases, compare AI-generated narratives with primary sources, and develop historical, digital, and ethical literacy within an inclusive and neurodiversity-aware learning environment.</p><a href=\"https://ddd.uab.cat/pub/llibres/2026/328624/inndocidepraedusup_a2026.pdf#page=69\" target=\"_blank\" rel=\"noopener noreferrer\">Read publication ↗</a></article>\n<article data-tags=\"2026|Carlos Heredia Chimeno|Neurodiversity;AI literacy|Editorial|Open\" class=\"card\"><span class=\"meta\">EDITORIAL · 2026</span><h3>Neurodiversity and Ancient Studies: From Accommodation to Inclusive Design</h3><p>Carlos Heredia Chimeno, <em>AI &amp; Antiquity</em> 2.2, 4–15. Advocates inclusive design that preserves academic standards while reducing unnecessary barriers.</p><a href=\"https://doi.org/10.64946/aiantiquity.v2i2.editorial\" target=\"_blank\" rel=\"noopener noreferrer\">Read editorial · DOI ↗</a><p class=\"doi\">DOI · 10.64946/aiantiquity.v2i2.editorial</p></article>\n<article data-tags=\"2026|Carlos Heredia Chimeno|AI literacy;Research ethics|Editorial|Open\" class=\"card\"><span class=\"meta\">EDITORIAL · 2026</span><h3>When References Mislead: Verification, AI Attribution, and Academic Bullying in Scholarly Evaluation</h3><p>Carlos Heredia Chimeno, <em>AI &amp; Antiquity</em> 2.1, 4–10. Examines scholarly verification, AI attribution and editorial responsibility.</p><a href=\"https://doi.org/10.64946/aiantiquity.v2i1.editorial\" target=\"_blank\" rel=\"noopener noreferrer\">Read editorial · DOI ↗</a><p class=\"doi\">DOI · 10.64946/aiantiquity.v2i1.editorial</p></article>\n<article data-tags=\"2025|Carlos Heredia Chimeno|Neurodiversity;AI literacy|Editorial|Open\" class=\"card\"><span class=\"meta\">EDITORIAL · 2025</span><h3>Opening the Conversation: Rethinking How We Teach Antiquity in the Age of AI</h3><p>Carlos Heredia Chimeno, <em>AI &amp; Antiquity</em> 1.1, 4–14. Introduces the journal’s approach to inclusive pedagogy and critical engagement with AI.</p><a href=\"https://doi.org/10.64946/aiantiquity.v1i1.editorial\" target=\"_blank\" rel=\"noopener noreferrer\">Read editorial · DOI ↗</a><p class=\"doi\">DOI · 10.64946/aiantiquity.v1i1.editorial</p></article>"
        extra_cards = extra_cards.replace('BOOK CHAPTER ·', t('BOOK CHAPTER|CAPÍTULO DE LIBRO|CAPÍTOL DE LLIBRE')+' ·').replace('Read publication ↗', t('Read publication ↗|Leer publicación ↗|Llegir publicació ↗')).replace('Read editorial · DOI ↗', t('Read editorial · DOI ↗|Leer editorial · DOI ↗|Llegir editorial · DOI ↗'))
        extra_cards = extra_cards.replace('|Book chapter|Open', '|'+t('Book chapter|Capítulo de libro|Capítol de llibre')+'|'+t('Open|Abierto|Obert')).replace('|Editorial|Open', '|Editorial|'+t('Open|Abierto|Obert'))
        pos = body.rfind('</article>')
        assert pos >= 0
        body = body[:pos+len('</article>')] + extra_cards + body[pos+len('</article>'):]
    if k=='game-studies':
        cases='<section id="cases" class="feature"><h2>'+t('Games in the classroom|Videojuegos en el aula|Videojocs a l’aula')+'</h2><p>'+t('Five prompts for comparative analysis. Choose a theme to explore.|Cinco propuestas de análisis comparado. Elige un tema para explorar.|Cinc propostes d’anàlisi comparada. Tria un tema per explorar.')+'</p>'+filters(t,['Theme|Tema|Tema'])+'<div class="cases">'
        for name,tag,question in GAMES:
            cases+=f'<article data-tags="{t(tag)}"><small>{t(tag)}</small><h3>{name}</h3><p>{t(question)}</p></article>'
        body=body.replace('<section id="playing"',cases+'</div></section><section id="playing"').replace('<a href="#playing">',f'<a href="#cases">{t("Cases|Casos|Casos")}</a><a href="#playing">')
        # Keep the symposium distinct from the manuscript call for Playing Antiquity.
        symposium = f"""<section id="hgsa-2027" class="gs-section gs-symposium" aria-labelledby="gs-hgsa-title">
  <div class="container">
   <div class="gs-symposium-card">
    <a class="gs-symposium-poster" href="assets/hgsa-2027-cfp-13-april.pdf" target="_blank" rel="noopener noreferrer">
     <img src="assets/hgsa-2027-poster-13-april.webp" width="354" height="500" loading="lazy" decoding="async" alt="{t('HGSA 2027 Call for Papers poster|Cartel de la convocatoria HGSA 2027|Cartell de la convocatòria HGSA 2027')}"/>
     <span>{t('View CFP (PDF) ↗|Ver convocatoria (PDF) ↗|Veure convocatòria (PDF) ↗')}</span>
    </a>
    <div class="gs-symposium-copy">
     <span class="gs-kicker">{t('HGSA 2027 · INTERNATIONAL SYMPOSIUM · CALL FOR PAPERS|HGSA 2027 · SIMPOSIO INTERNACIONAL · CONVOCATORIA ABIERTA|HGSA 2027 · SIMPOSI INTERNACIONAL · CONVOCATÒRIA OBERTA')}</span>
     <h2 id="gs-hgsa-title" lang="en">Visions of War and Empire</h2>
     <p class="gs-symposium-name" lang="en">First International Symposium on Historical Game Studies and Antiquity</p>
     <p>{t('Conflict, imperialism and resistance in historical videogames. We welcome proposals exploring how games represent, interpret and make the ancient world playable.|Conflicto, imperialismo y resistencia en los videojuegos históricos. Invitamos a presentar propuestas que exploren cómo los videojuegos representan, interpretan y convierten la Antigüedad en una experiencia jugable.|Conflicte, imperialisme i resistència en els videojocs històrics. Convidem a presentar propostes que explorin com els videojocs representen, interpreten i converteixen l’Antiguitat en una experiència jugable.')}</p>
     <div class="gs-symposium-facts">
      <div><span>{t('Symposium|Simposio|Simposi')}</span><strong><time datetime="2027-04-13">{t('13 April 2027|13 de abril de 2027|13 d’abril de 2027')}</time></strong><small>09:00–14:00 CEST</small></div>
      <div><span>{t('Abstract deadline|Plazo de resúmenes|Termini de resums')}</span><strong><time datetime="2027-02-07">{t('7 February 2027|7 de febrero de 2027|7 de febrer de 2027')}</time></strong><small>{t('Up to 300 words|Hasta 300 palabras|Fins a 300 paraules')}</small></div>
      <div><span>{t('Format|Formato|Format')}</span><strong>{t('Online · English|En línea · Inglés|En línia · Anglès')}</strong><small>{t('Free participation and attendance|Participación y asistencia gratuitas|Participació i assistència gratuïtes')}</small></div>
     </div>
     <p class="gs-symposium-organisers">{t('Organised by UAB and CIAW, in collaboration with Playing Antiquity – AI &amp; Antiquity.|Organizado por la UAB y CIAW, en colaboración con Playing Antiquity – AI &amp; Antiquity.|Organitzat per la UAB i el CIAW, en col·laboració amb Playing Antiquity – AI &amp; Antiquity.')}</p>
     <div class="gs-actions"><a class="gs-primary" href="assets/hgsa-2027-cfp-13-april.pdf" target="_blank" rel="noopener noreferrer">{t('Read the symposium CFP ↗|Leer la convocatoria del simposio ↗|Llegir la convocatòria del simposi ↗')}</a><a class="gs-secondary" href="mailto:carlos.heredia@uab.cat?subject=HGSA%202027%20-%20Abstract%20submission">{t('Submit an abstract|Enviar un resumen|Enviar un resum')}</a><a class="gs-symposium-link" href="{t('assets/events.html|assets/events-es.html|assets/events-ca.html')}#hgsa-2027">{t('Event details →|Detalles del evento →|Detalls de l’esdeveniment →')}</a></div>
    </div>
   </div>
  </div>
 </section>
"""
        marker = '<section id="questions"'
        assert body.count(marker) == 1
        body = body.replace(marker, symposium + '\n ' + marker, 1)
        body = body.replace('<a href="#questions">', f'<a href="#hgsa-2027">HGSA 2027</a><a href="#questions">', 1)
    if k=='resources':
        snippets=iter(GUIDES)
        body=re.sub('</article>',lambda m:'<details><summary>'+t('Text summary|Resumen en texto|Resum en text')+'</summary><p>'+t(next(snippets))+'</p></details></article>',body)
    if k=='privacy':
        body=body.replace('</h1>','</h1><p>'+t('Reading preferences are stored locally in this browser when changed. Reset them in the Aa menu to remove them.|Al cambiar las preferencias de lectura, se guardan en este navegador. Restablécelas en el menú Aa para eliminarlas.|En canviar les preferències de lectura, es desen en aquest navegador. Restableix-les al menú Aa per eliminar-les.')+'</p>',1)
    return body

def main():
    pages={}
    for lang in LANGS:
        def t(s):
            return s.split('|')[LANGS.index(lang)] if '|' in s else s
        for template in sorted((ROOT/'scripts/templates').glob('*.html.in')):
            key=template.stem.removesuffix('.html')
            if key=='seminar-2026' and lang!='en':
                continue
            raw=template.read_text('utf-8')
            source=raw if lang=='en' else localize(raw,template.stem,lang)
            body=re.search('<main[^>]*>(.*?)</main>',source,re.S)[1]
            parts=split_home(body,lang,t) if key=='index' else {key:enhance(key,body,t)}
            for k,content in parts.items():
                for anchor,target in ANCHORS.items():
                    dest=path(target,lang)+('#archeion' if anchor=='archeion' else '')
                    content=re.sub(r'href="(?:(?:index|ca|es)\.html)?#'+anchor+'"',f'href="{dest}"',content)
                result=shell(k,lang,t,content,source if k==key else '')
                pages[path(k,lang)]=result
    for name,page in pages.items():
        ids=re.findall(r'\bid="([^"]+)"',page)
        assert len(set(ids))==len(ids) and page.count('<h1')==1,name
        for href in re.findall(r'href="([^"]+)"',page):
            if href.startswith(('https:','mailto:','http:')):
                continue
            dest,_,frag=href.partition('#')
            dest=dest.removeprefix('../') or name
            if dest.endswith('.html'):
                assert dest in pages,(name,href)
                assert not frag or f'id="{frag}"' in pages[dest],(name,href)
        (ROOT/name).write_text(page+'\n',encoding='utf-8')
    sitemap=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for name in sorted(pages):
        sitemap.append(' <url><loc>'+BASE+('' if name=='index.html' else name)+'</loc></url>')
    (ROOT/'sitemap.xml').write_text('\n'.join(sitemap+['</urlset>','']),encoding='utf-8')
    print(f'Validated {len(pages)} static pages.')

if __name__=='__main__':
    main()

