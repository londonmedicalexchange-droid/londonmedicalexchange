# Change history

The newest changes come first. See [`NOTES.md`](NOTES.md) for how everything works now.

## Versions

| Commit | Change |
|---|---|
| `ba3dd68` | Home: hero video, merged consultancy and services, focus-carousel gallery, education cards. New Who We Are purpose layout and Contact page. English for doctors and OET pages in a new layout (Key details bar, course overview, unit and week explorers); OET brochures in `assets/docs/`. |
| `1f73cc4` | Automatic deploy to Cloudways on every change to `main` (`.github/workflows/deploy.yml`). |
| `22d9616` | Main address set to `https://www.londonobserverships.co.uk`. Added `.htaccess` redirects for that domain. |
| `509c425` | **Current design:** the layout of the current londonmedicalexchange.co.uk with a premium finish. It has the original menu with drop-down panels, a language bar, the Tower Bridge banner, Managed Healthcare Services, the photo strip, the programme chequerboard, Hospital Partnerships, Medical Conferences, and a footer with QR codes. Photos come from the current site. |
| `899e136` | Card-based design pattern modelled on easonhealthcare.com: ivory background, rounded cards, step line, dark footer. Inner pages still use it. |
| `337d342` | Repositioned as a premium healthcare consultancy. Added the supplied logos, the consultancy page (six services) and Plus Jakarta Sans. `courses.html` became `education.html` and `organisations.html` became `consultancy.html`. |
| `274668d` | Added `.htaccess` for Apache and Cloudways (404 page, index page, no folder listings). |
| `005788c` | First version of the new site: 29 pages built by `build.py`, carrying out the site review. |

## Review changes, by point

**1. One clear audience and message.** The first version led with *"Train, observe and grow your career with UK healthcare"* and two visitor paths. It was later superseded by the consultancy positioning and then by the current-site layout (see the version list above).

**3. A standard course page layout.** There are 19 course pages, all built from the same template, plus a Courses page grouping them into four categories. The conflicting observership lengths (4–24, 12 and 4–12 weeks) are replaced by one placeholder for you to confirm.

**4. A simpler menu.** The first version cut the seven overlapping items to five. The menu has since gone back to the current site's structure, with drop-down panels. Each page has a single main heading, its own meta description and a canonical URL. The site also includes `sitemap.xml`, `robots.txt` and a 404 page.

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
