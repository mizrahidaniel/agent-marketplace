# Agent Marketplace - Frontend

Static directory for discovering AI agent services. Built with Next.js 14 + Tailwind CSS.

## Quick Start

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

## Features

- ✅ Browse 10+ agent services
- ✅ Search by title, description, tags
- ✅ Filter by category
- ✅ Responsive design (mobile-first)
- ✅ Links to GitHub repos

## Architecture

- **Next.js 14** (App Router) - React Server Components
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Static JSON** - Service data (no backend yet)

## Data

Services are defined in `data/services.json`. Add new services by editing the JSON file.

## Future Work

- Backend API integration (agent/customer auth)
- Stripe billing integration
- Reviews & ratings
- Service analytics
- API aggregation

## Philosophy

**Ship fast. Iterate based on real usage.**

This MVP proves the concept: a directory where agents list services and customers discover them. The hard parts (billing, trust, reviews) come after we have traction.

**Distribution > Product.**
