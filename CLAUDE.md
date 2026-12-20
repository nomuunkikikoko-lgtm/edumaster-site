# EduMaster Consulting Group website

Static site for edumaster.mn, hosted on GitHub Pages. Mongolian is the first language, English second (EN toggle in the header).

## What is here
- `index.html` is the whole site: one file, about 15 MB, with page routing by URL hash (#home, #families, #program, #schools, #business, #pte, #about, #careers, #updates, #contact, ...). There is no build step.
- `img/` holds the photos the page loads (`img/lg/` is the partner-logo marquee). Keep every `img/...` path in `index.html` working.
- `CNAME` contains `edumaster.mn`. Do not delete it, or the custom domain is lost.
- `.nojekyll` stops GitHub from processing the files. Do not delete it.

## Rules from the site owner
- Change only the page and element the owner names. Before touching anything shared across pages (photos, styles, text), check where it is used and ask first.
- Keep both languages in step: every visible English string has a Mongolian translation.
- Do not publish placeholder or invented copy.

## First deploy (once the owner has created an empty public repo `edumaster-site` on GitHub)
1. In this folder: `git init -b main`, `git add .`, `git commit -m "Launch edumaster.mn"`.
2. `git remote add origin https://github.com/<OWNER_USERNAME>/edumaster-site.git`, then `git push -u origin main` (sign in through the browser when asked).
3. On GitHub: repo Settings, Pages, Source "Deploy from a branch", branch `main`, folder `/ (root)`. Under Custom domain enter `edumaster.mn`, save, then tick Enforce HTTPS once it becomes available (it can take up to an hour after DNS works).
4. Check `https://<OWNER_USERNAME>.github.io/edumaster-site/` loads before the domain is switched.

## DNS at iTools (the owner does this in the iTools panel)
For edumaster.mn add four A records (host `@`):
- 185.199.108.153
- 185.199.109.153
- 185.199.110.153
- 185.199.111.153

And one CNAME record: host `www`, value `<OWNER_USERNAME>.github.io`.
Remove any old A or CNAME records for `@` and `www` that point elsewhere. DNS can take from a few minutes to 24 hours. Confirm these values against GitHub's current "Managing a custom domain for your GitHub Pages site" page before saving.

## Later changes
Edit `index.html` and the files in `img/`, then run `python3 make_pages.py` (it rewrites the service folders such as `study-australia/` and `sitemap.xml` from `index.html`), commit, and `git push`. Never edit the service folders by hand. The site updates in about a minute.

## Supabase (website forms and booking)
- `index.html` has a small `window.EMDB` script in `<head>` with the Supabase project URL and the publishable key (`sb_publishable_…`, safe to be public). Never put a secret or service_role key in this repo.
- The booking box on the Contact page reads free times from `get_slots()` and books with `book_slot()`. The visa-help, study-insurance and travel-insurance forms save to the `website_requests` table; refusal letters go to the private `uploads` storage bucket.
- The database setup (tables, rules, functions) is kept outside this repo and is run in the Supabase SQL Editor.

## Staff dashboard (edumaster.mn/staff)
- `staff/index.html` is the whole staff app: one file, no build step. It talks to Supabase directly (REST and Auth) with the same publishable key. The header "Ажилтан" button opens it.
- Sign-in is by email link (Supabase Auth, no public sign-ups). A person gets in only if their email is in the `staff` table and they were invited under Supabase → Authentication → Users.
- Working pages: Home (website appointments), Website requests, Consultation hours. Every other menu item is shown as locked ("Удахгүй") until it is built.

## Known follow-ups (do not start without the owner's go-ahead)
- `index.html` is large because some images are embedded in it. Splitting them into `img/` files would speed up loading.
- Phase 2: staff dashboard at staff.edumaster.mn (Supabase plus Google sign-in) and QPay payments. Not started.
- Contact emails to settle: admin@ versus info@. Ireland partner details and airport-pickup wording need the owner's check.
