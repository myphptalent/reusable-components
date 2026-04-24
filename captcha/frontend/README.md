# CAPTCHA Frontend (React + Vite)

This frontend demonstrates how to use the CAPTCHA service APIs (Math, Image, reCAPTCHA).

## Setup

1. Install dependencies

```bash
cd frontend
npm install
```

2. Create a `.env` file (you can copy `.env.example`)

```bash
cp .env.example .env
# Edit VITE_API_BASE and VITE_RECAPTCHA_SITE_KEY as needed
```

3. Run the dev server

```bash
npm run dev
```
--OR--

```bash
CHOKIDAR_USEPOLLING=true npm run dev
```


Open http://localhost:5173

## Pages

- `/math` — Generate and verify Math CAPTCHA
- `/image` — Generate and verify Image CAPTCHA (shows image inline)
- `/recaptcha` — Get a reCAPTCHA token (v3 demo) and verify it

## Notes

- Ensure backend is running and CORS allows the frontend origin. The demo backend default is `http://localhost:8000` (see root README/services). If the backend runs on a different port, set `VITE_API_BASE` accordingly.
- For reCAPTCHA testing you can use Google's test keys (listed in `.env.example`).
