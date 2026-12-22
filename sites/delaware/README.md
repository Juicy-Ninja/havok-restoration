# Havok Restoration of Delaware site

Static site: the Waterline hero on top of the Dispatch home page, plus service, area, insurance, financing, about, contact and privacy pages.

- Copy: `content.py`. Layout: `build.py` (reuses pieces from `concepts/delaware/build.py`). Styles: `site.base.css`, `site.extra.css`.
- Rebuild: `python3 build.py`. HTML, `site.css`, `vercel.json`, `sitemap.xml` and `robots.txt` are generated.

## Launch
1. Set `FORM_ENDPOINT` in `build.py` to the HighLevel or Substation webhook. Until then the form tells people to call.
2. Set `LIVE = True` (removes noindex, opens robots.txt) and rebuild.
3. Create a Vercel project from this repo with root directory `sites/delaware` and no framework.
4. Move delaware.havokrestoration.com to it. `vercel.json` redirects the old WordPress URLs in `old-urls.txt` to the closest new page.

The old blog posts (about 260) are redirected to service pages, not migrated. Decide before launch whether to bring any over.
Rollback: point the domain back at WordPress.
