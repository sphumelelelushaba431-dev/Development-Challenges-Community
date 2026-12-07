# DCC front end — HTML, CSS and JavaScript

Static pages, with no framework or build step for normal use. `css/app.css` is compiled; phone validation uses the locally bundled `libphonenumber-js` build.

## Run

Start the Flask backend as described in `../backend/README.md`, then from this directory run:

```sh
python serve.py
```

Open http://localhost:3000. `serve.py` serves the frontend and proxies `/api` requests to the backend at `127.0.0.1:5000`.

## Configuration — `js/config.js`

```js
window.DCC_CONFIG = {
  apiBase: '/api', // proxied by serve.py to the Flask API
  demo: false      // true = sample data only; no backend or sign-in needed
};
```

To rebuild the bundled phone-number validator and country flags used by its picker:

```sh
npm install
npm run build:phone
npm run build:flags
```

`js/api.js` handles authentication tokens, role-based navigation, date conversion, and server-error messages.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home page with contact information and registration, login, and dashboard links |
| `public.html` + `js/public.js` | Public dashboard with impact metrics, progress, submissions, date filters, and dark mode |
| `login.html` + `js/login.js` | Login and forgotten-password flow |
| `register.html` + `js/register.js` | Terms, POPIA consent, and member registration |
| `workspace.html` + `js/workspace.js` | Signed-in member workspace; available actions depend on account role |
| `student.html`, `supervisor.html`, `representative.html`, `admin.html` | Legacy dashboards that redirect to `workspace.html` |
| `terms.html`, `privacy.html` | Terms and Conditions and the POPIA Privacy Policy |

## Shared code

| Path | Purpose |
|---|---|
| `js/config.js`, `js/api.js` | API configuration and client |
| `js/ui.js`, `js/charts.js` | Shared interface components and SVG charts |
| `js/keywords.js`, `js/matching.js` | Browser-side keyword extraction and matching, including demo tooling |
| `images/` | Home-page photo and favicon |
| `src/input.css`, `build.mjs` | Tailwind source for `css/app.css` |
