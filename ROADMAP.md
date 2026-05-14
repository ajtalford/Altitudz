# Altitudz Roadmap

## Phase 1 — MVP (DONE)
- [x] Portfolio homepage (hero, services, projects, stack, contact form)
- [x] Client dashboard (overview, analytics, messages, invoices, docs, profile)
- [x] AI chatbot (Groq/Anthropic)
- [x] SMS webhook (Twilio + AI)
- [x] Demo login
- [x] Django admin back office
- [x] Unit tests (43 passing)
- [x] CI/CD pipeline (GitHub Actions)
- [x] Tailwind + DaisyUI component framework
- [x] Mobile responsive (hamburger nav)
- [x] PostgreSQL ready (DATABASE_URL)
- [x] Railway deployment config (Procfile, whitenoise, gunicorn)

## Phase 2 — Growth & Conversion (DONE)
- [x] SEO: meta tags, Open Graph, sitemap.xml, robots.txt
- [x] Blog/Content: publish articles using existing CMS models
- [x] Testimonials section on homepage
- [x] Case studies: detailed project stories with results
- [x] Pricing page: Starter/Pro/Enterprise packages
- [x] Email capture: newsletter signup
- [x] Analytics tracking: Plausible (configurable via env var)
- [x] Email notifications: Django signals on new lead/message
- [x] Automated client onboarding: signup → account → welcome email → dashboard
- [x] Referral system: codes, tracking, share buttons
- [x] Stripe payments: checkout sessions, webhooks, Pay Now button

## Phase 3 — Scale & Automation (NEXT)
- [ ] AI Feature Builder: client uploads mockup → AI generates code → preview → approve → deploy
- [ ] File uploads in conversations (images, docs)
- [ ] PDF invoice generation (download/email)
- [ ] Excel/CSV data export
- [ ] Django Channels: real-time WebSocket chat
- [ ] Celery/Django-Q: background task queue (emails, AI processing)
- [ ] Redis caching for analytics
- [ ] Search across conversations, clients, invoices
- [ ] Client permissions & roles (admin vs viewer)
- [ ] Multi-tenant support (multiple organizations)

## Phase 4 — Platform
- [ ] Mobile app (React Native or Flutter)
- [ ] API (Django REST Framework) for integrations
- [ ] Webhook system: notify external services on events
- [ ] White-label: clients can brand their dashboard
- [ ] Marketplace: community plugins/templates
- [ ] Google Workspace integration (Docs, Sheets, Calendar)

## Backlog (polish)
- [ ] Favicon + meta tags
- [ ] 404/500 styled error pages
- [ ] Password reset flow
- [ ] Chatbot UX refinement (conversation history persistence)
- [ ] Custom domain setup
- [ ] Profile photo upload
- [ ] Dark/light theme toggle
