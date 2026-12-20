# The Cooking of Joy

Coming-soon page for the cookbook **The Cooking of Joy**.

Content by Joy Shewchuck. Written by Steve Jenkins. Expected spring 2027.

The page is plain HTML and CSS. Open `index.html` locally as-is. GitHub Pages publishes a stamped copy at [https://daimare9.github.io/the-cooking-of-joy/](https://daimare9.github.io/the-cooking-of-joy/).

## Edit the page copy

All visitor-facing words live in `index.html`, between the comments `PAGE COPY` and `END PAGE COPY`. Change the text there and leave the surrounding tags in place.

The book cover is `assets/cover.jpg`. It is also the image used when the page is shared. The address in the Open Graph tags is absolute, because share previews need a full URL. Every image, font, and stylesheet the page itself loads uses a relative path, so the site works from the project subpath.

## Connect the email signup

The “Get notified when the book is out” form is connected to [Kit](https://kit.com) (formerly ConvertKit) form `10324372`.

- Form action: `https://app.kit.com/forms/10324372/subscriptions`
- Method: `post`
- Email field: `name="email_address"`
- Hidden fields: none

The browser sends the form straight to Kit, including when JavaScript is turned off. Check Kit’s confirmation page to be sure the address arrived. The page does not load Kit’s external script.

Leave `action=""` to fall back to the placeholder. An empty action never sends the address anywhere and never pretends the signup worked. Submitting it shows **Signups open soon.** Visitors without JavaScript see that same note instead of a button.

## Publish

`.github/workflows/pages.yml` deploys the site to GitHub Pages on every push to `main`. The workflow copies the site, then stamps local CSS, image, font, and icon URLs with `?v=<short-sha>` so phones and returning visitors load the new files after each deploy. Open Graph and Twitter image URLs stay unversioned. `index.html` in the repository is left unstamped so it still works when opened locally.

One-time setup: in the repository **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.

The custom domain `thecookingofjoy.com` is live on GitHub Pages. It is configured in the repository Pages settings, and HTTPS is enforced.

## Files

- `index.html` — page and copy
- `styles.css` — layout and colors
- `scripts/cache-bust.py` — Pages build stamp for cache-busting
- `assets/cover.jpg` — book cover
- `favicon.svg` — tab icon
- `fonts/` — Fraunces and Source Sans 3, self-hosted under the SIL Open Font License (`fonts/OFL-Fraunces.txt`, `fonts/OFL-SourceSans3.txt`)
