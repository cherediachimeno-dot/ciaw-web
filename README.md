# CIAW

Run `python3 scripts/localize_ciaw.py` from the repository root with Python 3.10+ before committing changes. No third-party packages are required. Commit the generated HTML, citations and sitemap with the source changes. The Pages workflow rebuilds before deployment.

- Edit English content in `scripts/templates/` and translations in `locales/translations.json`. The index template supplies the sections of the home, about, journal, people, events, collaboration and neurodiversity pages.
- Navigation, translated section introductions, teaching prompts, bibliographic metadata, activity report and counts are in `scripts/localize_ciaw.py`. Keep the counts and catalogue metadata aligned with the listed records. Check the February 2027 call after its deadline.
- Shared presentation and behaviour live in `assets/home.css`, `assets/site.css` and `assets/site.js`. Existing specialist styles remain in `subpages.css` and `game-studies.css`.
- The Pages workflow publishes the assets directory recursively, including the new HTML routes and bibliographic downloads. The old seminar URL remains available. Old homepage fragment links are handled in `assets/site.js`.
- Preview via `python3 -m http.server 8080`. Verify navigation, keyboard focus, language switching, filters and reading settings at desktop and mobile widths. A successful build validates document headings, IDs, internal HTML links and fragments.
