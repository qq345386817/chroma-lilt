# ChromaLilt Web

Static marketing, help, support, and privacy pages for ChromaLilt (iPhone, iPad, Mac, and Apple Vision Pro).

Production domain: `https://chroma-lilt.luopeike.com`

## Build

```sh
python3 scripts/build_site.py
```

The generator writes localized static HTML files under:

- `en-US/`
- `zh-Hans/`
- `zh-Hant/`
- `ja/`
- `ko/`
- `de-DE/`
- `fr-FR/`
- `es-ES/`

## SEO & GEO Conventions

- Cloudflare Pages serves extensionless pretty URLs (`/<locale>/`, `/<locale>/help`, `/<locale>/support`, `/<locale>/privacy-policy`) with HTTP `200`, and `308`-redirects `.html` paths. All canonicals, `hreflang`, `og:url`, internal links, JSON-LD, and `sitemap.xml` entries strictly use clean URLs.
- Root pages (`index.html`, `help.html`, `support.html`, `privacy-policy.html`) provide language detection without `<meta http-equiv="refresh">`, plus a full semantic `<h1>` fallback linking directly to all 8 localized editions.
- `sitemap.xml` lists all 32 canonical localized URLs with `xhtml:link` alternate references.
- `75d509198323dfd0d6f9d73ed4a84249.txt` hosts the IndexNow ownership verification key. After deploying content updates, run `python3 scripts/submit_indexnow.py` to submit all 32 canonical URLs from `sitemap.xml` to `https://api.indexnow.org/indexnow` (supports `--dry-run` and `--skip-verify`).
- `llms.txt` and `llms-full.txt` provide concise and full machine-readable summaries for generative search and LLM crawlers.
