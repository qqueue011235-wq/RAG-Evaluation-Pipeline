# Project Context

This is a Next.js 15 web application using TypeScript, Tailwind CSS, and Drizzle ORM.

## Commands

- **Install dependencies:** `pnpm install`
- **Start dev server:** `pnpm dev`
- **Run test suite:** `pnpm test`
- **Lint code:** `pnpm lint`

## Code Style & Conventions

- Use **TypeScript strict mode**; avoid `any` types.
- Use 2-space indentation and single quotes.
- Prefer named exports over default exports.
- Place all API routes inside `app/api/`.

## Boundaries

- Never commit `.env` files or secrets.
- Do not modify files inside the `/migrations` directory manually.
