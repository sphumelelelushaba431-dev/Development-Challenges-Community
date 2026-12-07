/* Front-end settings.
   apiBase  proxied by serve.py to the local Flask backend.
   demo     true = run without a backend, using the built-in sample data (no sign-in needed). */
window.DCC_CONFIG = {
  apiBase: '/api',
  demo: false
};
