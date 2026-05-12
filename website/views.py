from django.shortcuts import render, redirect


SERVICES = [
    {
        "icon": "terminal",
        "title": "Development",
        "description": "Full-stack Python applications built for scale. FastAPI, Django — from prototype to production on GCP, Azure, and Railway.",
    },
    {
        "icon": "brain",
        "title": "Artificial Intelligence",
        "description": "LLM pipelines, autonomous agents, RAG systems, and fine-tuned models. Turning research into deployed, revenue-generating products.",
    },
    {
        "icon": "rocket",
        "title": "Release Management",
        "description": "CI/CD pipelines, GitHub Actions, Docker, Kubernetes. Automated testing, staged rollouts, and zero-downtime deployments.",
    },
    {
        "icon": "shield",
        "title": "Cyber Security",
        "description": "Threat modeling, secure code review, penetration testing, and compliance. Building systems that are hardened from day one.",
    },
    {
        "icon": "users",
        "title": "Consulting",
        "description": "Technical strategy for startups and enterprises. Architecture reviews, team mentoring, and AI adoption roadmaps.",
    },
    {
        "icon": "chart",
        "title": "Data Science",
        "description": "Statistical modeling, predictive analytics, and data pipelines. Turning raw data into decisions with Python, Pandas, and PyTorch.",
    },
]

STATS = [
    {"value": "50+", "label": "Projects Delivered"},
    {"value": "5+", "label": "Years Experience"},
    {"value": "20+", "label": "Communities Built"},
    {"value": "99.9%", "label": "Uptime Delivered"},
]

STACK = [
    "Python", "FastAPI", "Django", "LangChain", "PyTorch",
    "Docker", "Kubernetes", "Terraform", "GitHub Actions",
    "GCP", "Azure", "AWS", "Railway",
    "PostgreSQL", "Redis", "ChromaDB",
    "Linux", "Bash", "Git",
]

PROJECTS = [
    {
        "title": "Autonomous Agent Platform",
        "description": "Multi-agent orchestration system with tool use, memory, and real-time reasoning. Deployed on GCP Cloud Run serving 10k+ daily requests.",
        "tags": ["Python", "LangChain", "FastAPI", "GCP"],
        "category": "AI",
    },
    {
        "title": "Enterprise RAG Pipeline",
        "description": "Production retrieval-augmented generation handling 50k+ documents with hybrid search, re-ranking, and hallucination guardrails.",
        "tags": ["Python", "ChromaDB", "OpenAI", "Docker"],
        "category": "AI",
    },
    {
        "title": "Zero-Trust Security Gateway",
        "description": "API gateway with mTLS, JWT validation, rate limiting, and real-time threat detection. Reduced attack surface by 80%.",
        "tags": ["Python", "FastAPI", "Redis", "Kubernetes"],
        "category": "Security",
    },
    {
        "title": "CI/CD Orchestration Engine",
        "description": "Custom release management platform automating build, test, and deploy across 30+ microservices with rollback capabilities.",
        "tags": ["GitHub Actions", "Docker", "Terraform", "Python"],
        "category": "DevOps",
    },
    {
        "title": "Community Intelligence Dashboard",
        "description": "Real-time analytics platform tracking engagement, sentiment, and growth metrics across community channels.",
        "tags": ["Django", "PostgreSQL", "D3.js", "WebSockets"],
        "category": "Development",
    },
    {
        "title": "Predictive Maintenance System",
        "description": "ML pipeline processing IoT sensor data to predict equipment failures 72 hours in advance with 94% accuracy.",
        "tags": ["PyTorch", "Pandas", "FastAPI", "Azure ML"],
        "category": "Data Science",
    },
]

TESTIMONIALS = [
    {
        "quote": "Altitudz built our AI agent platform in 6 weeks. It handles 10k daily requests and hasn't gone down once. Their team thinks in production, not prototypes.",
        "name": "Sarah Chen",
        "role": "CTO, DataFlow Systems",
    },
    {
        "quote": "The security audit they ran saved us from a critical vulnerability before launch. Worth every penny. We now have them on retainer for all our security needs.",
        "name": "Marcus Rivera",
        "role": "VP Engineering, SecureStack",
    },
    {
        "quote": "We went from zero CI/CD to fully automated deployments across 30 microservices. Altitudz didn't just set it up — they trained our team to own it.",
        "name": "Priya Patel",
        "role": "Head of DevOps, CloudNine",
    },
]

PRICING = [
    {
        "name": "Starter",
        "price": "2,500",
        "period": "per project",
        "description": "For startups and small teams that need a focused engagement.",
        "features": [
            "Single project scope",
            "Up to 4 weeks",
            "Weekly check-ins",
            "Source code delivery",
            "30-day post-launch support",
        ],
        "cta": "Get Started",
        "featured": False,
    },
    {
        "name": "Pro",
        "price": "7,500",
        "period": "per month",
        "description": "For growing companies that need ongoing engineering and AI support.",
        "features": [
            "Dedicated engineer",
            "Unlimited projects",
            "Daily standups",
            "CI/CD pipeline setup",
            "Security audits included",
            "Priority response (< 2hr)",
            "Dashboard access",
        ],
        "cta": "Go Pro",
        "featured": True,
    },
    {
        "name": "Enterprise",
        "price": "Custom",
        "period": "tailored",
        "description": "For organizations that need a full engineering team and strategic partnership.",
        "features": [
            "Dedicated team (2-5 engineers)",
            "Architecture & strategy",
            "24/7 on-call support",
            "Compliance & security hardening",
            "AI adoption roadmap",
            "Quarterly business reviews",
            "Custom SLA",
        ],
        "cta": "Contact Us",
        "featured": False,
    },
]

SOCIAL_LINKS = [
    {"name": "GitHub", "url": "https://github.com", "path": "M12 0C5.374 0 0 5.373 0 12c0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23A11.509 11.509 0 0112 5.803c1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576C20.566 21.797 24 17.3 24 12c0-6.627-5.373-12-12-12z"},
    {"name": "LinkedIn", "url": "https://linkedin.com", "path": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"},
    {"name": "Twitter", "url": "https://twitter.com", "path": "M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-4.714-6.231-5.401 6.231H2.747l7.73-8.835L1.254 2.25H8.08l4.253 5.622zm-1.161 17.52h1.833L7.084 4.126H5.117z"},
]


def home(request):
    return render(request, 'website/home.html', {
        'services': SERVICES,
        'stats': STATS,
        'stack': STACK,
        'projects': PROJECTS,
        'testimonials': TESTIMONIALS,
        'socials': SOCIAL_LINKS,
    })


def pricing(request):
    return render(request, 'website/pricing.html', {
        'plans': PRICING,
    })


def subscribe(request):
    from django.contrib import messages as django_messages
    from .models import Subscriber
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            _, created = Subscriber.objects.get_or_create(email=email)
            if created:
                django_messages.success(request, "You're subscribed! We'll keep you posted.")
            else:
                django_messages.info(request, "You're already subscribed.")
    return redirect('website:home')


def robots_txt(request):
    from django.http import HttpResponse
    content = "User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /dashboard/\nSitemap: https://altitudz.dev/sitemap.xml\n"
    return HttpResponse(content, content_type='text/plain')


def sitemap_xml(request):
    from django.http import HttpResponse
    urls = ['/', '/pricing/']
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url in urls:
        xml += f'  <url><loc>https://altitudz.dev{url}</loc></url>\n'
    xml += '</urlset>'
    return HttpResponse(xml, content_type='application/xml')


def contact(request):
    from django.contrib import messages as django_messages
    from .forms import ContactForm
    from clients.models import Client, IntakeForm

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            client, _ = Client.objects.get_or_create(
                email=data['email'],
                defaults={'name': data['name'], 'status': 'lead'},
            )
            IntakeForm.objects.create(
                client=client,
                form_data={
                    'name': data['name'],
                    'email': data['email'],
                    'service': data['service'],
                    'message': data['message'],
                },
                status='pending',
            )
            django_messages.success(request, 'Message sent! We\'ll get back to you within 24 hours.')
            return redirect('website:home')
        else:
            django_messages.error(request, 'Please fix the errors below and try again.')
            return render(request, 'website/home.html', {
                'services': SERVICES,
                'stats': STATS,
                'stack': STACK,
                'projects': PROJECTS,
                'socials': SOCIAL_LINKS,
                'contact_form': form,
            })

    return redirect('website:home')


CASE_STUDIES = [
    {
        "title": "AI-Powered Customer Support Platform",
        "client": "DataFlow Systems",
        "problem": "DataFlow's support team was drowning in 2,000+ daily tickets with an average 18-hour response time. Manual triage was inconsistent, and 40% of tickets were routed to the wrong department.",
        "solution": "We built a multi-agent AI system using LangChain and FastAPI that auto-classifies, prioritizes, and drafts responses for incoming tickets. Integrated with their existing Zendesk workflow via webhooks. Deployed on GCP Cloud Run with auto-scaling.",
        "results": "Response time dropped from 18 hours to 12 minutes. Correct routing increased to 96%. The support team now handles 3x volume with the same headcount, saving $420K/year in staffing costs.",
        "tags": ["Python", "LangChain", "FastAPI", "GCP"],
    },
    {
        "title": "Zero-Trust API Security Overhaul",
        "client": "SecureStack",
        "problem": "A penetration test revealed 14 critical vulnerabilities across SecureStack's microservice mesh. API keys were hardcoded, inter-service communication was unencrypted, and there was no rate limiting or anomaly detection.",
        "solution": "Designed and implemented a zero-trust API gateway with mTLS between all services, JWT validation, dynamic rate limiting, and real-time threat detection using custom ML models. Migrated all secrets to HashiCorp Vault.",
        "results": "All 14 critical vulnerabilities eliminated. Attack surface reduced by 80%. Passed SOC 2 Type II audit on first attempt. Anomaly detection catches and blocks suspicious patterns within 200ms.",
        "tags": ["Python", "FastAPI", "Redis", "Kubernetes"],
    },
    {
        "title": "Predictive Maintenance for Manufacturing",
        "client": "Industrial Dynamics",
        "problem": "Industrial Dynamics was losing $2M annually to unplanned equipment downtime. Sensor data from 500+ IoT devices was collected but unused — sitting in raw CSV exports with no analysis pipeline.",
        "solution": "Built an end-to-end ML pipeline: real-time data ingestion from IoT sensors, feature engineering with Pandas, predictive models in PyTorch, and a Django dashboard for operations teams. Deployed on Azure with automated retraining every 48 hours.",
        "results": "The system predicts equipment failures 72 hours in advance with 94% accuracy. Unplanned downtime reduced by 67%, saving $1.3M in the first year. Operations team now makes data-driven maintenance decisions.",
        "tags": ["PyTorch", "Pandas", "Django", "Azure ML"],
    },
]


def case_studies(request):
    return render(request, 'website/case_studies.html', {
        'case_studies': CASE_STUDIES,
    })


def signup(request):
    from django.contrib.auth.models import User
    from django.contrib.auth import login
    from django.core.mail import send_mail
    from django.conf import settings as django_settings
    from clients.models import Client

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        company = request.POST.get('company', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')
        form_data = {'name': name, 'email': email, 'company': company}

        if not name or not email or not password:
            return render(request, 'registration/signup.html', {
                'error': 'Name, email, and password are required.',
                'form_data': form_data,
            })

        if password != password_confirm:
            return render(request, 'registration/signup.html', {
                'error': 'Passwords do not match.',
                'form_data': form_data,
            })

        if len(password) < 8:
            return render(request, 'registration/signup.html', {
                'error': 'Password must be at least 8 characters.',
                'form_data': form_data,
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'registration/signup.html', {
                'error': 'An account with this email already exists.',
                'form_data': form_data,
            })

        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name.split()[0] if name else '',
            last_name=' '.join(name.split()[1:]) if len(name.split()) > 1 else '',
        )

        # Create client profile
        new_client = Client.objects.create(
            name=name,
            email=email,
            company=company,
            status='active',
        )

        # Handle referral code
        ref_code = request.POST.get('ref', '') or request.GET.get('ref', '')
        if ref_code:
            from clients.models import Referral
            try:
                referrer = Client.objects.get(referral_code=ref_code)
                Referral.objects.create(
                    referrer=referrer,
                    referred_email=email,
                    status='signed_up',
                )
            except Client.DoesNotExist:
                pass

        # Send welcome email
        try:
            send_mail(
                subject='Welcome to Altitudz!',
                message=(
                    f'Hi {name},\n\n'
                    f'Welcome to Altitudz! Your account has been created.\n\n'
                    f'You can now access your dashboard at any time to manage conversations, '
                    f'view invoices, and track your projects.\n\n'
                    f'If you have any questions, reply to this email or reach out at hello@altitudz.dev.\n\n'
                    f'— The Altitudz Team'
                ),
                from_email=django_settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,
            )
        except Exception:
            pass

        # Log in and redirect to dashboard
        login(request, user)
        return redirect('dashboard:index')

    return render(request, 'registration/signup.html')


def demo_login(request):
    from django.contrib.auth import authenticate, login
    user = authenticate(request, username='demo', password='demo1234')
    if user:
        login(request, user)
        return redirect('dashboard:index')
    return redirect('login')


import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


SYSTEM_PROMPT = """You are the Altitudz AI assistant — a helpful, concise chatbot on the Altitudz website.

Altitudz builds smart communities through:
- Development: Full-stack Python apps (FastAPI, Django), deployed on GCP, Azure, Railway
- Artificial Intelligence: LLM pipelines, autonomous agents, RAG systems, fine-tuned models
- Release Management: CI/CD, GitHub Actions, Docker, Kubernetes, zero-downtime deployments
- Cyber Security: Threat modeling, secure code review, penetration testing, compliance
- Consulting: Technical strategy, architecture reviews, team mentoring, AI adoption roadmaps
- Data Science: Statistical modeling, predictive analytics, Python/Pandas/PyTorch

Keep responses short (2-3 sentences max). Be friendly and professional.
If someone asks about pricing, tell them to fill out the contact form or email hello@altitudz.dev.
If you don't know something specific, say so and suggest they reach out directly."""


def _get_ai_reply(message):
    """Get AI reply using Groq (Llama 3) with Anthropic as fallback."""
    groq_key = getattr(settings, 'GROQ_API_KEY', '')
    anthropic_key = getattr(settings, 'ANTHROPIC_API_KEY', '')

    if groq_key:
        from groq import Groq
        client = Groq(api_key=groq_key)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            max_tokens=256,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
        )
        return response.choices[0].message.content

    elif anthropic_key:
        import anthropic
        client = anthropic.Anthropic(api_key=anthropic_key)
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=256,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": message}],
        )
        return response.content[0].text

    return None


@csrf_exempt
def chat(request):
    """Website chatbot endpoint."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)

    try:
        data = json.loads(request.body)
        message = data.get('message', '').strip()
        if not message:
            return JsonResponse({'error': 'Empty message'}, status=400)

        reply = _get_ai_reply(message)
        if not reply:
            return JsonResponse({
                'reply': "I'm not configured yet. Please reach out to hello@altitudz.dev directly!"
            })

        return JsonResponse({'reply': reply})

    except Exception:
        return JsonResponse({
            'reply': "Sorry, I'm having trouble right now. Please try the contact form or email hello@altitudz.dev."
        })


@csrf_exempt
def sms_webhook(request):
    """Twilio SMS webhook — receives incoming SMS, replies with AI."""
    if request.method != 'POST':
        return HttpResponse(status=405)

    from twilio.twiml.messaging_response import MessagingResponse

    incoming_msg = request.POST.get('Body', '').strip()
    from_number = request.POST.get('From', '')

    # Get AI reply
    reply_text = _get_ai_reply(incoming_msg) if incoming_msg else "Hey! Send me a question about Altitudz services."

    if not reply_text:
        reply_text = "Thanks for reaching out! Email us at hello@altitudz.dev and we'll get back to you."

    # Optionally log the conversation
    from clients.models import Client
    from conversations.models import Conversation, Message
    try:
        client = Client.objects.filter(phone=from_number).first()
        if client:
            convo, _ = Conversation.objects.get_or_create(
                client=client, subject=f"SMS from {from_number}",
                defaults={'status': 'open'},
            )
            Message.objects.create(conversation=convo, sender_type='client', content=incoming_msg)
            Message.objects.create(conversation=convo, sender_type='staff', content=reply_text)
    except Exception:
        pass

    # Build Twilio response
    resp = MessagingResponse()
    resp.message(reply_text)
    return HttpResponse(str(resp), content_type='text/xml')
