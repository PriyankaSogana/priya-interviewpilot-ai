# Priya AI local hardening patch

This patch is based on the project ZIP uploaded on 2026-12-15. It contains targeted code changes only; it does not include `.env` files or secrets.

## Apply
From the project root, extract this ZIP over the existing project, preserving directory paths. Review the diff before committing.

## Required local configuration
1. Add `JWT_SECRET_KEY` to `backend/.env` (generate a fresh random value; do not use the example placeholder).
2. Keep your current `DATABASE_URL` and `GEMINI_API_KEY` entries.
3. Create `frontend/.env.local` with `VITE_API_BASE_URL=http://localhost:8000`.
4. Restart both Uvicorn and Vite after applying.

## Production
Set `JWT_SECRET_KEY` and `VITE_API_BASE_URL` in the respective hosting environments. For Render, set the backend JWT secret in Render's environment variables. For Vercel, set `VITE_API_BASE_URL` to the deployed backend URL and redeploy the frontend.

## Notes
- `Divakar AI` UI labels are changed to `Priya AI`. The LICENSE copyright holder is intentionally not changed.
- Interview submit/end and resume analysis now require authentication; interview sessions are checked against their owning user.
- This does not solve the in-memory interview-session limitation: sessions are lost on backend restart and are not shared across multiple worker processes. Persisting interview state is a separate follow-up task.
- Review frontend API calls and run the complete user journey after applying.
