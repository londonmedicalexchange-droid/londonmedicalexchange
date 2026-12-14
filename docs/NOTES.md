# London Medical Exchange website: project notes

These notes cover how the new website is built, hosted, deployed and edited, plus what is still to do.
Last updated: 14 December 2026.

---

## 1. At a glance

| What | Where |
|---|---|
| Live website | https://www.londonobserverships.co.uk |
| Source code | https://github.com/londonmedicalexchange-droid/londonmedicalexchange (public repository) |
| Live branch | `main`. Every change here is deployed automatically. |
| Working branch | `claude/add-website`, kept the same as `main` |
| Hosting | Cloudways, application **London Medical Exchange** (its own app, separate from easonhealthcare.com) |
| Domain registrar and DNS | IONOS, domain `londonobserverships.co.uk` |
| SSL certificate | Let's Encrypt, issued by Cloudways for `londonobserverships.co.uk` and `www.londonobserverships.co.uk` |
| Old website | https://www.londonmedicalexchange.co.uk (Wix), still live and unchanged |
| Private design preview | https://claude.ai/artifact/My5PHAtieD3zAFopVs2d9K (a snapshot for review, not the live site) |

---

## 2. How the site is made

The site is a **static website**: plain HTML, CSS and JavaScript, with no database, WordPress or plugins.
One Python script writes every page.

```
build.py                    All text, courses, services and page templates. Edit this.
assets/site.css             The design (colours, layout, fonts).
assets/site.js              Menu, drop-down panels, photo strip, enquiry forms.
assets/img/                 Photos (taken from the current Wix site, resized).
assets/fonts/               Plus Jakarta Sans, stored locally so no visitor data goes to Google.
assets/logo-*.png, lme-*.png    Your logos. favicon.png and apple-touch-icon.png come from the bar mark.
site/                       The finished website, written by build.py. Do not edit by hand.
.github/workflows/deploy.yml    The automatic deploy to Cloudways.
docs/                       These notes and the change history.
```

`build.py` creates 29 pages:

- home, consultancy, education, observerships, about, contact
- privacy, cookies, terms, 404
- 19 course pages in `courses/`

It also writes `sitemap.xml`, `robots.txt` and `.htaccess`.

### Main settings in `build.py`

- **`CONFIG`**: company details shown on every page, such as the legal name, company number, registered office, ICO number, phone, email, WhatsApp, WeChat ID, form endpoint and social links. It also holds `site_url`, set to `https://www.londonobserverships.co.uk`.
- **`COURSES`**: the 19 programmes. Each one becomes a page with the same layout: who it's for, format, length, price, start dates, what you'll gain, FAQs and an apply form.
- **`CONSULTANCY`**: the six consultancy services, shown in the Services menu, the consultancy page and the footer.
- **`TEAM`**, **`SECTORS`**, **`PROCESS`**, **`ORG_SERVICES`**: content for the about and consultancy pages.

### Placeholders

Anything written `[[like this]]` in `build.py` is a detail still to be supplied.
It shows on the page **highlighted in yellow**.
There are currently 93 in `build.py`, which appear 390 times across all 29 pages, because company details repeat in every footer.
Search `build.py` for `[[` to find them.

---

## 3. How to make a change

### Option A: with Claude (easiest)
Ask for the change. Claude edits `build.py`, rebuilds, and pushes to `main`. The site updates within about a minute.

### Option B: on the GitHub website (no software needed)
1. Open the repository, click `build.py`, then click the pencil icon (**Edit this file**).
2. Make the change, for example replace a `[[Price]]` placeholder with the real price.
3. Click **Commit changes…**, choose **Commit directly to the `main` branch**, and confirm.
4. GitHub rebuilds and deploys automatically. Check progress in the **Actions** tab.

Note: the deploy rebuilds the site from `build.py`, so the live site is always up to date.
The `site/` folder stored in GitHub is only refreshed when someone runs `build.py` on a computer, so it can lag behind. This doesn't affect the live site.

### Option C: on your computer
```bash
git pull
```
Edit `build.py`, then build and check the site locally:
```bash
python3 build.py
```
Open `site/index.html` in a browser to check it. Then publish:
```bash
git add -A && git commit -m "Describe the change" && git push
```

### Photos and logos
Put new images in `assets/img/` (JPEG, about 1600–2000px wide), reference them in `build.py`, and push.

---

## 4. Automatic deploy (GitHub to Cloudways)

`.github/workflows/deploy.yml` runs on every change to `main`, and can be run by hand:
**Actions → Deploy to Cloudways → Run workflow**.

What it does:
1. Gets the code and runs `python3 build.py`.
2. Connects to Cloudways over SFTP with the application's credentials.
3. Mirrors `site/` into `public_html/site` on the server.
   - Files removed from the site are also removed from the server.
   - The `.well-known` folder is left alone, because Let's Encrypt uses it to renew the certificate.

### Repository secrets
These are stored encrypted in GitHub under **Settings → Secrets and variables → Actions**. Their values are never written in the code.

| Secret | Where to find it |
|---|---|
| `CLOUDWAYS_HOST` | Cloudways → Servers → your server → Public IP |
| `CLOUDWAYS_USER` | Cloudways → London Medical Exchange app → Access Details → Application Credentials → username |
| `CLOUDWAYS_PASSWORD` | the same place → password |

If you change the application password in Cloudways, update `CLOUDWAYS_PASSWORD` in GitHub as well, or deploys will fail.

### Reading the result
- **Green tick:** deployed.
- **Yellow warning "Cloudways secrets are not set yet":** nothing was uploaded. Add the secrets and run it again.
- **Red cross:** open the run, then the **Upload to Cloudways** step, to see the error. The usual causes are a wrong password, SFTP access disabled on the app, or a changed server IP.

The first successful deploy was on 14 December 2026, about 18:03 UTC.

### Cloudways' own Git deployment
The app was also connected to GitHub through Cloudways' **Deployment via Git** (branch `main`, using a read-only deploy key on GitHub).
**Don't click Pull there any more.** The GitHub workflow now does the deploying, and using two methods can leave files out of step.
The deploy key can stay, or can be removed under GitHub → Settings → Deploy keys.

---

## 5. Hosting on Cloudways

- **Application:** London Medical Exchange, a Custom App (plain PHP), on the same server as easonhealthcare.com.
- **WebRoot:** `public_html/site`, set in Application Settings → General.
- **Domains** (Domain Management):
  - `www.londonobserverships.co.uk` (primary)
  - `londonobserverships.co.uk` (extra)
- **Kept separate from easonhealthcare.com.** The domain was first added to the Eason app. It was moved to its own app so that deploying this site can never overwrite easonhealthcare.com. The Eason certificate was reissued for its own domains only.
- **Caching:** Cloudways runs Varnish, a page cache, in front of the site. After a deploy, visitors can briefly see older pages. To clear it, go to the app → Application Settings → Varnish → **Purge**.

---

## 6. Domain and DNS (IONOS)

Records for `londonobserverships.co.uk` under IONOS → Domains & SSL → DNS:

| Type | Host name | Points to |
|---|---|---|
| A | `@` | the Cloudways server's Public IP |
| CNAME (or A) | `www` | `londonobserverships.co.uk` (or the same IP) |
| AAAA | `@` | **deleted**, as Cloudways uses IPv4 only here |
| MX and other email records | | unchanged |

Both names were confirmed pointing at the Cloudways server on 14 December 2026.
If the server's IP ever changes, update the A record here **and** the `CLOUDWAYS_HOST` secret in GitHub.

---

## 7. SSL certificate

- Let's Encrypt certificate, installed in the app → SSL Certificate.
- It covers `londonobserverships.co.uk` and `www.londonobserverships.co.uk`.
- The current certificate is valid until **14 March 2027**. Cloudways renews it automatically.
- If renewal ever fails, check the DNS still points at the server, then reinstall the certificate from the same page.

---

## 8. Web address and redirects

- **Main address:** `https://www.londonobserverships.co.uk` (`site_url` in `build.py`). It is used in each page's canonical link, its social sharing tags, the sitemap and robots.txt.
- **Redirects:** `.htaccess` (written by `build.py`) should send `londonobserverships.co.uk` and plain `http://` to `https://www.londonobserverships.co.uk`, and show the site's own 404 page.
  - The rules only apply to that domain, so the Cloudways test address keeps working.
  - Let's Encrypt checks (`/.well-known/`) are never redirected.
- **Status at 14 December 2026:** these rules were **not yet taking effect** on the live server. See open item 1 in section 9.

---

## 9. Open items

### Hosting
1. **Redirects and custom 404 page aren't working on the live server.** At the last check:
   - `londonobserverships.co.uk` (without www) and `http://` returned the page instead of redirecting.
   - A missing page showed the server's plain "404 Not Found" rather than `404.html`.
   - `.htaccess` was uploaded, so the server is not applying it, or the cache is serving old responses.

   Try these in order:
   - Purge Varnish.
   - In the app → SSL Certificate, turn on **HTTPS Redirection** or **Enforce HTTPS**.
   - If the www and 404 rules still don't apply, ask Cloudways support whether `.htaccess` overrides are enabled for the app's webroot.
2. **The address without www showed the old Cloudways placeholder page** ("PHP Stack") from the Varnish cache. Purging Varnish should fix it.
3. **Redirects from old Wix addresses.** When the old domain moves, or if you want old links to keep working, map the old Wix paths (for example `/englishfordoctors`) to the new pages (for example `/courses/english-for-doctors.html`).

### Content
4. **Fill in the yellow placeholders:**
   - company details: legal name, company number, registered office, ICO number, WhatsApp, WeChat ID
   - course prices, lengths, start dates and FAQs
   - the observership length
5. **Confirm photo rights.** Every photo was copied from the current Wix site, so confirm you own or licence them, especially the Tower Bridge banner and any stock images.
6. **Check the six consultancy service descriptions** (`CONSULTANCY` in `build.py`). They were drafted from your current site, so make sure they match what you actually offer.
7. **Legal review.** The privacy policy, cookie policy and terms are drafts, and are marked as drafts on the page.
8. **Proofread** the final wording, ideally by a native-English editor.
9. **Other languages.** The language bar shows 中文, 日本語 and العربية greyed out as "Coming soon". No translated pages exist yet.

### Enquiries
10. **Decide where enquiry forms go.** `form_endpoint` in `CONFIG` is empty, so forms currently open the visitor's own email app with the enquiry pre-filled to hello@. Set it to a form service (such as Formspree or Basin) to receive enquiries directly.
11. **Analytics.** The site sets no cookies, so it has no cookie banner. If you add Google Analytics or similar, you will also need a consent banner and an update to the cookie policy.

### Tidying
12. **Contact email.** It is still `hello@londonmedicalexchange.co.uk`. If email moves to the new domain, change `email` in `CONFIG`.
13. **`preview-home.png`** in the repository root is an old screenshot and can be deleted.
14. **`actions/checkout@v4`** shows a "Node.js 20 is deprecated" warning in GitHub Actions. It is harmless for now. Move to the next major version when one is available.

---

## 10. Decisions so far

- **Starting point:** a review of the current Wix site. Every suggestion was carried out except the proof and credibility section (testimonials, client logos, statistics), which was left out on purpose.
- **Positioning:** London Medical Exchange presented as a premium healthcare consultancy, with education and training as one service line.
- **Brand:** the four supplied logos are used across the site. Colours are taken from the logo: navy `#002a8c`, blue and peach `#f0b878`.
- **Design:**
  - An Eason-style card design was tried first.
  - The final design keeps the **layout of the current londonmedicalexchange.co.uk** with a more premium finish, on the home page, header, menu and footer.
  - The inner pages keep the card style.
- **Domain:** `londonobserverships.co.uk` is the main address of the new site.
- **Hosting:** Cloudways, in its own application separate from easonhealthcare.com, with DNS at IONOS.
- **Deploy:** automatic from GitHub `main` over SFTP, instead of clicking Pull in Cloudways.
- **Repository:** public on GitHub, with the Claude GitHub App installed so changes can be pushed.

The full list of changes is in [`CHANGELOG.md`](CHANGELOG.md).

---

## 11. Troubleshooting

| Problem | Check |
|---|---|
| A change isn't showing on the live site | The Actions tab shows a green tick for the latest commit. Purge Varnish in Cloudways. Hard-refresh the browser (Ctrl/Cmd+Shift+R). |
| Deploy fails with a login or authentication error | The Cloudways app password or username changed: update the GitHub secrets. SFTP access is enabled on the app. |
| Security warning in the browser | Cloudways → app → SSL Certificate shows both domains and hasn't expired. DNS still points at the server. |
| Site shows "PHP Stack" or "403 Forbidden" | WebRoot is `public_html/site`. The latest deploy succeeded. Purge Varnish. |
| A yellow highlighted box on a page | That's a placeholder: fill it in within `build.py`. |
| Need to undo a change | On GitHub, open the commit and use **Revert**, or ask Claude. Reverting `main` redeploys the earlier version. |
