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

To rebuild the bundled phone-number validator and the country flags used by its picker:

```sh
npm install
npm run build:phone
npm run build:flags
```

`js/api.js` handles authentication tokens, role-based navigation, date conversion, and server-error messages.

## Pages

| File | What it is |
|---|---|
| `index.html` | Home: background photo, How it can assist, Contact, and Register / Login / Dashboard buttons |
| `public.html` + `js/public.js` | Public dashboard for visitors: impact metrics, progress strip, previous solutions, submissions by area, date-range calendar, dark mode |
| `login.html` + `js/login.js` | Login and forgotten password |
| `register.html` + `js/register.js` | Step 1: Terms and Conditions + POPIA consent. Step 2: the member form |
| `workspace.html` + `js/workspace.js` | The only page after sign-in. Buttons are gated by the role saved on the account: Student, Representative, and other member roles |
| `student.html`, `supervisor.html`, `representative.html`, `admin.html` | Old dashboards — redirect to `workspace.html` |
| `terms.html`, `privacy.html` | Terms and Conditions, and the Privacy Policy (POPIA) |

## Shared code

| File | What it does |
|---|---|
| `js/config.js`, `js/api.js` | Backend address and API client |
| `js/ui.js` | Header, notifications, profile panel (including photo upload), settings, meetings, pop-up windows, date-range calendar, layout helpers |
| `js/charts.js` | Donut, bar and bullet charts drawn in SVG, with hover tooltips |
| `js/keywords.js`, `js/matching.js` | Browser copy of keyword extraction and matching, used in demo mode and by `tools/keyword-tester.html`. With the backend, the server's Python model decides |
| `images/` | Home photo and favicon |
| `src/input.css`, `build.mjs` | Tailwind source of `css/app.css`. Only needed if you change the styles (`npm install tailwindcss@4 && node build.mjs`) |
