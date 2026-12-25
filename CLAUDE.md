# Foothill Student Advocacy Hub

A static, mobile-first website for Foothill College students, run by Ivy Hoang (Foothill's SSCCC delegate). Ivy is new to coding: explain steps in short, plain language and do the technical parts for them.

If `CLAUDE.local.md` exists, it holds private notes. **This repository is public**: never copy anything from it, or any private link, personal email or unapproved plan, into a tracked file, commit message or issue.

## Hard rules

- Never invent bills, statuses, positions, people, dates, quotes or contacts. Use official sources, and keep a clearly marked "Placeholder" pill where a fact is missing.
- Stay nonpartisan. Separate official SSCCC or ASFC positions from general explanation.
- No accounts and no data collection on the site. Student forms are Google Forms.
- Contact email on the site is foothilladvocacyhub@gmail.com only.
- The Hub is the highlight. Boba & Bills is one of its events.

## Build and publish

`docs/` is the live site, served by GitHub Pages from `main`. Its `index.html` and `discussion-guide.html` are generated, so edit `src/` and rebuild:

    python3 tools/build.py                      # src/ -> docs/ (standard library only)
    python3 -m http.server 8000 -d docs         # preview at http://localhost:8000

Pushing to `main` publishes to everyone. Show Ivy the change first and push once they say to.

- `src/index.base.html`: every page except Boba & Bills. One file with the CSS, pages (`section.view`) and script.
- `src/boba-bills.html`: the Boba & Bills page. The build scopes its CSS under `#v-boba-bills` and renames clashing ids. At load its poll moves into Your Voice (`#your-voice-poll`) and its sign-up into Get Involved (`#get-involved-join`).
- `src/discussion-guide.md`: becomes the printable `docs/discussion-guide.html`.
- `src/data/*.csv`: SSCCC active bills. After changing it run `python3 tools/bills-table.py [csv] [total] "[date]"`, then the build.
- Images go in `docs/img/` and are referenced as `img/name.jpg`. Resize photos to about 900px and strip location data first.
- `src/404.html` becomes the "page not found" page. The link preview (title, description, `img/share.jpg`) is written by `tools/build.py`. Both need the full web address: when the domain changes, edit the one `SITE` line there.
- The privacy note is `#contact-faq-privacy`. Update it whenever a form asks for something new or visit counting is added.
- Use relative links only. The site lives in a subfolder (`/foothill-advocacy-hub/`) now and will move to its own domain later.
- `tools/build.py` finds exact strings in the source. If it stops with an AssertionError, a marker it needs was edited: fix the marker or the script, not the output.

## Links and QR codes

Pages: `#home #about-ssccc #bills #civic-ed #boba-bills #research #toolkit #get-involved #your-voice #transparency #contact-faq`. Sections use a dash: `#<page>-<section>`, such as `#boba-bills-poll`, `#boba-bills-feedback`, `#boba-bills-join`. Keep these working, because they go on printed QR codes. `#events` opens Home's "Coming up" section.

## Design

Read `.ux-profile.md` before any UI or wording change. In short: burgundy red, black, white, silver grays and creamy brown; the Apple system font (San Francisco) with Geist for everyone else, light weights only (400 and 500); tight Inter 700 only for big numbers, dates and initiative names; Gaegu handwriting only on Boba & Bills titles and buttons; never yellow, orange, purple, pink or green (Ivy, Dec 2026); square corners everywhere; the project's own line icons; warm plain wording; WCAG 2.1 AA. Check 375px and 1280px wide, light and dark. If the UI/UX skills (`page-patterns`, `viewports`, `ux-audit` and others) are installed, use them.

## Facts on the site (confirmed by Ivy, December 2026)

- Boba & Bills launch: January 2027, exact date to be announced, Library Quad. Boba is free while supplies last. Say "today", not "tonight".
- ASFC public meetings: Thursdays 2 to 4 p.m., Toyon Room 2020 and Zoom.
- ASFC Welcome Center, Fall 2026 only (ends Dec 25): Mon to Thu 8 to 5, Fri 8 to 3. Winter hours need confirming.
- Region IV Delegate Assembly: January 2027, date to be announced. Ivy adds Region IV meetings by hand. Regional Affairs Director: Nikil Gowda, radregioniv@ssccc.org.
- Who runs it: the Hub is Ivy's own project and also an ASFC subcommittee.
- Instagram: @foothilladvocacyhub.
- Support services are in `#contact-faq-help`, from Foothill's official pages (checked December 2026). Recheck the phone numbers and rooms each quarter.
- Three initiatives: INSIGHT (understand student problems through evidence), IMPACT (develop policy solutions and resolutions), Boba & Bills (engage and educate).
- Sign-up checkbox wording must match the Google Form's options exactly, or prefilled links break.
- Bills table: 24 SSCCC 2026 active bills, last updated Dec 5, 2026. Full database: the Airtable link on the Bills page. The 2027–28 session began in December 2026, so new bills will be needed.
- Best bill sources: SSCCC board minutes (official positions), the Chancellor's Office chaptered legislation report, leginfo.legislature.ca.gov.
- "What is SSCCC?" is explained only on About SSCCC.

## Still open

- Boba & Bills date, time, RSVP link, dairy-free options, topics and recap photos. The "Past Boba & Bills" section is commented out in `src/boba-bills.html` until the first recap.
- ASFC leadership names and photos. The "Meet your representatives" cards on Boba & Bills are hidden for now.
- Student research survey link. Seven "Coming soon" research boxes are commented out in `src/index.base.html`; bring each back when it has content.
- Featured legislation (marked "Coming January 2027")
- IMPACT details
- Own domain: when Ivy buys one at Cloudflare, add it in GitHub under Settings > Pages, point the DNS at GitHub Pages and turn on HTTPS. Reprint or redirect QR codes.
