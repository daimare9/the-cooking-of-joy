# The Cooking of Joy

Coming-soon page for the cookbook **The Cooking of Joy**.

Content by Joy Shewchuck. Written by Steve Jenkins. Expected spring 2027.

The page is plain HTML and CSS. There is no build step. It is published with GitHub Pages at [https://daimare9.github.io/the-cooking-of-joy/](https://daimare9.github.io/the-cooking-of-joy/).

## Edit the page copy

All visitor-facing words live in `index.html`, between the comments `PAGE COPY` and `END PAGE COPY`. Change the text there and leave the surrounding tags in place.

The book cover is `assets/cover.jpg`. It is also the image used when the page is shared. The address in the Open Graph tags is absolute, because share previews need a full URL. Every image, font, and stylesheet the page itself loads uses a relative path, so the site works from the project subpath.

## Connect the email signup

The “Get notified when the book is out” form does not send mail yet. No email service is chosen.

While the form has no provider, submitting it does **not** sign anyone up and does not show a success message. It shows **Signups open soon.** Visitors without JavaScript see that same note instead of a button.

To connect a service later:

1. Open `index.html` and find `<form id="notify-form"`.
2. Set that form’s `action` to your provider’s form endpoint. This attribute is the only place the URL goes. Example: `action="https://example.com/subscribe"`.
3. Most providers expect `method="post"`, which is already set. Change the method if yours asks for `get`.
4. The email field is `name="email"`. If the provider expects a different name (Mailchimp often uses `EMAIL`), rename that attribute to match.
5. If the provider needs extra hidden fields, paste them inside the form, under the email field.
6. Leave `action=""` to keep the current behavior. An empty action never pretends the signup worked.

After you set a real `action`, the browser sends the form straight to that provider, including when JavaScript is turned off. Check the provider’s own confirmation page to be sure the address arrived.

## Publish

`.github/workflows/pages.yml` deploys the site to GitHub Pages on every push to `main`.

One-time setup: in the repository **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.

There is no custom domain yet, and there is no `CNAME` file.

## Files

- `index.html` — page and copy
- `styles.css` — layout and colors
- `assets/cover.jpg` — book cover
- `favicon.svg` — tab icon
- `fonts/` — Fraunces and Source Sans 3, self-hosted under the SIL Open Font License (`fonts/OFL-Fraunces.txt`, `fonts/OFL-SourceSans3.txt`)
