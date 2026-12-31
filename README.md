# Edacheck project website

Standalone Russian website for `https://edacheck.ru`, intended for GitHub Pages.
The publishable site is entirely inside `public/`: HTML, CSS, and local assets.
No JavaScript, package dependencies, analytics, remote fonts, or build downloads.

## Local preview

Requires Python 3.12+ and Make:

```sh
make build
make run
```

Open http://localhost:4173. Stop with Ctrl+C. Override the port with
`make run PORT=4174`. The server binds only to loopback and serves only `public/`.

## GitHub Pages

The repository is `edacheck/product`. Use pull requests to promote changes
through `dev` and a fresh `release/*` branch to `main`. After the `check` job
passes, the owner reviews the PR and approves the `owner-review` job in
GitHub Actions. The owner can approve a PR they opened; no second developer
is required.

When publication is approved, enable **Settings > Pages > Source >
GitHub Actions** and verify the domain, DNS and HTTPS settings for
`edacheck.ru`, which is declared in `public/CNAME`. Then manually run
**Project Pages** from `main` to deploy `public/`. Pull requests, pushes and
local previews do not deploy the site.

## Content and design

- Product scope and colors come from the application's README and theme.
- Header, footer and favicon reuse `assets/svg/Food_Wordmark.svg` from the app.
- The short app description is adapted from the application's README.
- The hero and feature cards show Android Bench screenshots with fictional data.
  Website copies in `public/assets/screenshots/` omit the Android system bars.
- Keep the nine original captures and checksums in the private screenshot
  archive, not in `public/`. Use these captures to plan the RuStore shots,
  not as proof of what the signed release shows.
- The contact address and legal links use existing public project information.
- Header and hero download buttons are disabled until the RuStore listing is ready.
  Replace them with `.button` links to the actual listing when its URL is available.
- The support text follows the project's grant notes, including "Технологии".
- Fund logo source: https://s1349794.smrtp.ru/GroundAvionics/assets/head_logo_fasie.png
- Platform logo source: https://univertechpred.ru/local/templates/mo/assets/img/header-logo__1.svg

The supplied reference provides the Fund logo; the Fund website blocked direct
access during implementation. Confirm logo variants against the grant's current
publication materials before public launch. Both logos are served locally.

Edit `public/index.html` for content, `public/style.css` for layout, and
`public/screenshot.css` for the screenshot areas. Keep each screenshot's
descriptive alt text and intrinsic dimensions in sync with its local PNG.
Legal documents remain at `https://legal.edacheck.ru/`.
