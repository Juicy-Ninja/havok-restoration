# havokrestoration.com — brand site (v1)

Static brand site for Havok Restoration: mission, the Havok Standard, brand family, location finder,
contact, and the pages a Telnyx 10DLC brand/campaign review needs (privacy, terms, SMS terms, SMS opt-in program page).

- Edit business facts in `SITE` at the top of `scripts/build.py`, then run `python3 scripts/build.py`.
- Styles: `assets/site.css` · Behavior (motion, radar cursor, synthesized UI sound + mute, ZIP router, forms): `assets/site.js`.
- Forms post JSON to `SITE["form_endpoint"]` (HighLevel / Substation webhook). Blank = opens a pre-filled email.
- Hosting: Vercel, `vercel.json` (cleanUrls, trailing slash). No build step on Vercel; HTML is committed.

Compliance URLs: /privacy/ · /terms/ · /sms-terms/ · /sms/ (opt-in form + sample messages) · /contact/ (optional SMS consent boxes).
