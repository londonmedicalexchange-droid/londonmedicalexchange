# London Medical Exchange website

The website of London Medical Exchange: a premium healthcare consultancy covering education and training, observerships, hospital partnerships and medical conferences.

- **Live site:** https://www.londonobserverships.co.uk
- **Hosting:** Cloudways (its own "London Medical Exchange" app). DNS is at IONOS.
- **Deploys:** automatic. Every change to the `main` branch goes live within about a minute.

**Full notes:** [`docs/NOTES.md`](docs/NOTES.md) covers editing, deploys, hosting, DNS, SSL, open items and troubleshooting.
**Change history:** [`docs/CHANGELOG.md`](docs/CHANGELOG.md).

## Quick start

All text lives in **`build.py`**. Edit it, then run:

```bash
python3 build.py
```

The finished website is written to **`site/`**. Push to `main` and GitHub deploys it to Cloudways automatically.
You can also edit `build.py` directly on the GitHub website and commit to `main`; the deploy rebuilds the site for you.

| File | What it holds |
|---|---|
| `build.py` | All text, courses (`COURSES`), consultancy services (`CONSULTANCY`), company details (`CONFIG`) and page templates |
| `assets/site.css` | The design |
| `assets/site.js` | Menu, drop-down panels, photo strip, enquiry forms |
| `assets/img/` | Photos |
| `.github/workflows/deploy.yml` | Automatic deploy to Cloudways |

## Placeholders

Anything written `[[like this]]` in `build.py` is a detail still to be supplied, such as prices, dates, company number or WeChat ID.
It shows **highlighted in yellow** on the page, so nothing unfinished goes unnoticed. Search `build.py` for `[[` to find them all.

## Still to do before launch

The full list is in [`docs/NOTES.md`](docs/NOTES.md#9-open-items). The main items:

1. Fill in the yellow placeholders, especially company details, prices, lengths and start dates.
2. Confirm you have the rights to the photos, which were taken from the current Wix site.
3. Check the six consultancy service descriptions.
4. Have the privacy policy, cookie policy and terms reviewed by a legal adviser.
5. Set where enquiry forms are sent (`form_endpoint` in `CONFIG`).
6. Get the server to apply `.htaccess`, so the redirects to `https://www` and the custom 404 page work.
