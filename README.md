# London Medical Exchange — new website (draft)

A fast, static website for London Medical Exchange. It has no database and no plugins, and works on any web host (Netlify, Cloudflare Pages, GitHub Pages, or ordinary shared hosting).

## How to edit and rebuild

All text lives in **`build.py`**. Edit it, then run:

```bash
python3 build.py
```

The finished website is written to the **`site/`** folder. Upload the contents of that folder to your web host. The design is in `assets/site.css`; the menu and enquiry forms are in `assets/site.js`.

- **Company details** (legal name, company number, WhatsApp, WeChat and so on): fill in `CONFIG` at the top of `build.py` once, and every page updates.
- **Courses**: each course is one entry in `COURSES`. Every course page uses the same layout: who it's for, format, length, price, start dates, what you'll gain, FAQs, and an apply form with the course already selected.
- **Placeholders**: anything written `[[like this]]` is a detail I didn't know. It shows **highlighted in yellow** on the page, so nothing goes live by accident. Search `build.py` for `[[` to find them all.

## Layout (latest)

The site now follows the **layout of the current londonmedicalexchange.co.uk**, with a more premium finish:

- **Header:** logo, a language bar (English, 中文, 日本語, العربية) and the original menu: Postgraduate Courses · Healthcare Training · OET · Medical English · Services · Who We Are · Contact Us. Healthcare Training, Medical English and Services open drop-down panels like the current site's.
- **Home page, in the original order:** London skyline banner → Managed Healthcare Services → partnership and event photos → the four programme blocks in a chequerboard → Hospital Partnerships → Medical Conferences → footer.
- **Footer:** offices, education links, Services links with photos, WeChat and WhatsApp QR codes, and social links.
- **Photos:** taken from the current site and saved in `assets/img/`, resized for fast loading. Please confirm you hold the rights to reuse them, especially the London skyline and any stock images.
- **Languages:** only English exists so far. The other languages show in the bar but are greyed out until translated pages are added.

## Positioning and brand (update)

The site now presents London Medical Exchange as a **premium healthcare consultancy**, with education and training as one service line.

- **Menu:** Consultancy · Education and training · About · Contact, plus a "Book a consultation" button.
- **Consultancy page (`consultancy.html`):** six service lines, who we work with, the engagement process and a consultation form. The service descriptions are in `CONSULTANCY` in `build.py`. They expand on the services described on your current site, so **please check they match what you offer**.
- **Education and training (`education.html`):** all 19 programme pages, plus the observerships page.
- **Brand:** your logos are in `assets/`: `logo-colour.png` for the header, `logo-white.png` for the footer, `lme-colour.png` for the mobile header, `lme-white.png` as a background mark, and a favicon made from the bar mark. Colours come from the logo: navy `#002a8c`, blue `#4f82f7` and peach `#f0b878`.
- **Design pattern:** warm ivory background, see-through header over a dark banner, a "How can we help?" finder bar with popular links, two-tone headings, rounded cards with icons, a numbered step line, and a dark footer.
- **Banner photo:** save a landscape photo (at least 2000px wide, one you have the rights to) as `assets/hero.jpg` and rebuild. It's used automatically behind the home page banner with a navy overlay.
- **Typeface:** Plus Jakarta Sans, stored with the site (`assets/fonts/`), so no visitor data goes to Google.
- **Address changes:** `courses.html` is now `education.html`, and `organisations.html` is now `consultancy.html`.

## What changed, by review point

**1. One clear audience and message.** The homepage now leads with *"Train, observe and grow your career with UK healthcare"*, then splits visitors into two paths: "I'm a healthcare professional" and "I represent a hospital or organisation". The old "Grow Your Business with LME" button is gone.

**3. A standard course page layout.** There are 19 course pages, all built from the same template, plus a Courses page grouping them into four categories. The conflicting observership lengths (4–24, 12 and 4–12 weeks) are replaced by one placeholder for you to confirm.

**4. A simpler menu.** The seven overlapping items are now five: Courses, Observerships, For organisations, About and Contact, plus an "Enquire" button. Each page has a single main heading, its own meta description and a canonical URL. The site also includes `sitemap.xml`, `robots.txt` and a 404 page.

**5. Enquiry forms and messaging.** There is an enquiry form on every course page, the Contact page and the organisations page. Course pages pre-select their course. The forms include a consent box linked to the privacy policy and a hidden anti-spam field. WhatsApp and WeChat buttons appear on every course page, the Contact page and the footer.
  - **Where forms are sent:** until you set `form_endpoint` in `CONFIG`, a form opens the visitor's own email app with the enquiry already written, addressed to hello@. To receive enquiries directly, set `form_endpoint` to a form service (such as Formspree, Basin or Netlify Forms) or your own server.

**6. Legal basics.** The site includes a privacy policy (UK GDPR), a cookie policy and terms and conditions, and the footer shows company number, registered office and ICO registration. **These pages are drafts and are marked as such on the page. Have them checked by a legal adviser before launch.** The site currently sets no cookies, so it needs no cookie banner. If you add Google Analytics or similar later, you will need a consent banner.

**7. Proofreading.** All wording has been rewritten in British English. Corrections from the current site:

| Current site | New site |
|---|---|
| "Contact us for enrolement" | "enrol" / "Apply or enquire" |
| "…healthcare professionalsis as a globally recognised…" | Rewritten OET description |
| "London Medical Exchnage" | London Medical Exchange |
| "Welcome to London Medical, where we specialize…" | "We help you plan and run successful medical conferences…" |
| "you be expected to complete…" | "you give a 15-minute presentation…" |
| "English for GP's" | English for GPs |
| "The course aims to :" | "What you'll gain" |
| "Our range of online course teaches…" | Rewritten |
| "London Subway Travel Card" | London travel card |
| "Copyright © 2024" | © 2026 |
| "4 to 24 week" vs "12 week" vs "4 to 12 weeks" | One length, marked for you to confirm |

**Not done, as you asked:** point 2. The site has no proof or credibility section (testimonials, logos, statistics). QMUL and UCL are mentioned only where they describe a course.

## Before launch

1. Fill in the yellow placeholders, especially prices, lengths, start dates and company details.
2. Add your logo file and photos. The header currently uses a text logo.
3. Set where the enquiry form is sent (`form_endpoint`).
4. Have the privacy policy, cookies page and terms reviewed by a legal adviser.
5. Have the final wording checked by a native-English editor.
6. Set up redirects from the old Wix page addresses (such as `/englishfordoctors` → `/courses/english-for-doctors.html`) so existing Google results and links keep working.
7. Decide whether to rebuild the Chinese, Arabic and Japanese versions. They are not included yet.

## Web address

The site's main address is **https://www.londonobserverships.co.uk** (`site_url` in `build.py`).
It is used in the sitemap, robots.txt and each page's canonical and sharing tags.
`.htaccess` sends `londonobserverships.co.uk` and plain `http://` visitors to that address.
This only happens on that domain, so the Cloudways test address keeps working. Let's Encrypt checks are left alone.
Install the SSL certificate in Cloudways (SSL Certificate → Let's Encrypt, for both
`londonobserverships.co.uk` and `www.londonobserverships.co.uk`) as soon as the DNS points at the server.
The contact email is still `hello@londonmedicalexchange.co.uk`; change `email` in `build.py` if that moves too.

## Automatic deploy

`.github/workflows/deploy.yml` deploys the site whenever the `main` branch changes.
It rebuilds the site and copies `site/` to `public_html/site` on the Cloudways app over SFTP.
It needs three repository secrets (GitHub → Settings → Secrets and variables → Actions):

| Secret | Where to find it |
|---|---|
| `CLOUDWAYS_HOST` | Cloudways → Servers → Public IP |
| `CLOUDWAYS_USER` | Cloudways → your app → Access Details → Application Credentials → username |
| `CLOUDWAYS_PASSWORD` | the same place → password |

Until the secrets are added, the workflow runs but skips the upload, with a warning.
To redeploy by hand, open Actions → Deploy to Cloudways → Run workflow.
