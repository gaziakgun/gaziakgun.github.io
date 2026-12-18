# Gazi Akgün | Local review and implementation plan

The academicpages branch starts from c45f36e. The original al-folio site remains on archive/al-folio. The Git bundle includes both branches. Pushes to main publish through GitHub Actions.

## Run locally

With Ruby 3.3 and Bundler installed, run `bundle install` then `bundle exec jekyll serve --host 127.0.0.1`. For the prebuilt version run `python3 -m http.server 8000 --bind 127.0.0.1 --directory preview` from the extracted review package. Open http://127.0.0.1:8000/ for the prebuilt version or port 4000 for Jekyll.

## Implemented

- Use a focused local fork of [AcademicPages](https://github.com/academicpages/academicpages.github.io), based on Minimal Mistakes. The archive, default and sidebar templates and base path include come from upstream. The header, author profile, footer and CSS are customized. No remote theme or client scripts are needed.
- Keep six routes in _data/navigation.yml. Edit the page Markdown, _projects collection and _data/profile.yml. The CV PDF is the original project file.
- Keep only public records in _data/publications.yml. Use a unique id, a quoted ISO date at available precision, year, category, ordered authors, title, venue and DOI for scholarly publications. For granted patents or registered designs, use the `Patents and Registered Designs` category and supply `patent_type`, `patent_number` and a verified `Patent` (direct record) or `Registry` (issuing-office search) URL instead of DOI. Use the official inventor order and grant/registration date. Add optional Paper, PDF, Code, Video and Dataset URLs only after verification. Use the category spellings in publications.md. Never commit confidential submissions. Compare normalized titles and identifiers, and reconcile preprints with versions of record before adding them.
- Run `python3 tools/bib.py` with PyYAML installed to check for duplicate IDs, titles and DOIs and regenerate individual BibTeX files. Remove obsolete exports if deleting entries. Rebuild Jekyll.
- Attach approved media in _data/media.yml under mobility, control or robotics. Each takes a list of objects with image (including GIF) or video, alt and caption. Use paths under /assets/. No project illustrations were assumed to be research evidence.

## Verification and remaining review

All 26 original DOI records and five additional public ORCID records matched Crossref by author and work. Use https://api.crossref.org/works/ followed by the DOI to inspect the source. The orcid_match field records whether the DOI appeared in the public works feed for 0000-0002-8154-5883. Two SoutheastCon 2024 entries were verified from the original bibliography and Crossref only. Prefer print year where present, including 2020 for the exoskeleton paper first published online in 2019. No separate preprint versions were identified. Some publishers blocked automated requests. PDF links were checked for PDF content. Google Scholar returned HTTP 429, so coverage remains provisional.

The CUIP team page linked in the profile confirmed the appointment and supplied the local portrait (UTC gazi-1-web.jpg). Confirm portrait reuse, biography, teaching, PDF currency and publication coverage before release. Add approved scientific media when available. Repeat desktop and mobile review after content changes. Approved for publication at https://gaziakgun.github.io/.
