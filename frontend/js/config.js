/* Front-end settings.
   apiBase  served by serve.py, which proxies /api to the local Flask backend.
   demo     false = use the Flask API (registrations and roles are saved).
            true  = use the built-in sample data only; nothing is persisted. */
window.DCC_CONFIG = {
  apiBase: '/api',
  demo: false
};
