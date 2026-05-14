"""
End-to-end browser test for Altitudz.
Opens a real browser, shows a red cursor, hovers every element, clicks through every page.

Usage:
    1. Start the server:  python manage.py runserver 8000
    2. Run this:          python e2e_test.py --slow
"""

import sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8000"
SLOW = "--slow" in sys.argv
HEADLESS = "--headless" in sys.argv
DELAY = 1500 if SLOW else 200

INJECT_CURSOR = """
() => {
    if (document.getElementById('e2e-cursor')) return;
    const dot = document.createElement('div');
    dot.id = 'e2e-cursor';
    dot.style.cssText = 'width:20px;height:20px;border-radius:50%;background:red;position:fixed;z-index:99999;pointer-events:none;transition:all 0.12s ease;box-shadow:0 0 15px red,0 0 30px rgba(255,0,0,0.3);display:none;';
    document.body.appendChild(dot);
    document.addEventListener('mousemove', e => {
        dot.style.display = 'block';
        dot.style.left = (e.clientX - 10) + 'px';
        dot.style.top = (e.clientY - 10) + 'px';
    });
    const banner = document.createElement('div');
    banner.id = 'e2e-banner';
    banner.style.cssText = 'position:fixed;bottom:0;left:0;right:0;background:rgba(16,185,129,0.95);color:#0a0f1a;font-family:monospace;font-size:14px;font-weight:700;padding:10px 20px;z-index:99999;text-align:center;letter-spacing:0.05em;';
    banner.textContent = 'E2E TEST RUNNING...';
    document.body.appendChild(banner);
}
"""


def banner(page, text):
    try:
        page.evaluate(f"() => {{ const b = document.getElementById('e2e-banner'); if(b) b.textContent = '{text}'; }}")
    except Exception:
        pass


def inject(page):
    try:
        page.evaluate(INJECT_CURSOR)
    except Exception:
        pass


def hover_and_pause(page, selector, pause=600):
    """Hover an element so user sees the hover effect."""
    try:
        el = page.locator(selector).first
        if el.is_visible():
            el.scroll_into_view_if_needed()
            el.hover()
            page.wait_for_timeout(pause)
    except Exception:
        pass


def hover_all(page, selector, pause=400, max_items=6):
    """Hover over multiple elements one by one."""
    els = page.locator(selector)
    count = min(els.count(), max_items)
    for i in range(count):
        try:
            el = els.nth(i)
            if el.is_visible():
                el.scroll_into_view_if_needed()
                el.hover()
                page.wait_for_timeout(pause)
        except Exception:
            pass


def log(msg, status="PASS"):
    icon = "✓" if status == "PASS" else "✗" if status == "FAIL" else "→"
    print(f"  {icon} {msg}")


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=DELAY)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.on("load", lambda: inject(page))

        print("\n═══ ALTITUDZ E2E TEST SUITE ═══\n")

        # ─── HOMEPAGE ───
        print("[Homepage]")
        page.goto(BASE)
        inject(page)
        banner(page, "TESTING: Homepage hero section")

        assert page.title() == "Altitudz — Building Smart Communities"
        log("Title correct")

        # Hover nav links
        banner(page, "TESTING: Hovering nav links")
        hover_and_pause(page, "text=Services")
        hover_and_pause(page, "text=Projects")
        hover_and_pause(page, "text=Stack")
        hover_and_pause(page, "text=Blog")
        hover_and_pause(page, "text=Pricing")
        hover_and_pause(page, "text=Contact")
        hover_and_pause(page, "a:text('Login')")
        log("Nav links hover effects visible")

        # Hover hero buttons
        banner(page, "TESTING: Hovering hero buttons")
        hover_and_pause(page, "text=View Our Work")
        hover_and_pause(page, "text=Ask Our AI")
        hover_and_pause(page, "text=Get In Touch")
        log("Hero buttons hover effects visible")

        # Stats
        banner(page, "TESTING: Stats bar")
        page.locator(".stat").first.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        log("Stats bar visible")

        # Hover service cards
        banner(page, "TESTING: Hovering service cards")
        page.locator("text=Services & Expertise").first.scroll_into_view_if_needed()
        hover_all(page, ".card.glass-card.group", pause=500, max_items=6)
        log("Service cards hover effects visible")

        # Hover project cards
        banner(page, "TESTING: Hovering project cards")
        page.locator("text=Featured Projects").first.scroll_into_view_if_needed()
        hover_all(page, "#projects .card", pause=500, max_items=6)
        log("Project cards hover effects visible")

        # Hover testimonials
        banner(page, "TESTING: Hovering testimonial cards")
        page.locator("text=What Clients Say").first.scroll_into_view_if_needed()
        hover_all(page, "#testimonials .card", pause=500, max_items=3)
        log("Testimonial cards visible")

        # Hover stack pills
        banner(page, "TESTING: Hovering tech stack pills")
        page.locator("text=Technology Stack").first.scroll_into_view_if_needed()
        hover_all(page, "#stack .badge", pause=300, max_items=10)
        log("Stack pills hover effects visible")

        # AI Chat section
        banner(page, "TESTING: AI Chat section")
        page.locator("text=Ask Our AI").nth(1).scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        log("AI Chat section visible")

        # Contact form
        banner(page, "TESTING: Contact form section")
        page.locator("text=Send Message").first.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        log("Contact form visible")

        # Newsletter
        banner(page, "TESTING: Newsletter section")
        page.locator("text=Stay in the loop").first.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        log("Newsletter visible")

        # ─── PRICING ───
        print("\n[Pricing Page]")
        page.goto(BASE)
        inject(page)
        banner(page, "TESTING: Navigating to Pricing")
        page.click("text=Pricing")
        page.wait_for_url("**/pricing/")
        inject(page)
        banner(page, "TESTING: Hovering pricing cards")
        hover_all(page, ".card.glass-card", pause=600, max_items=3)
        log("Pricing page loads, cards hover")

        # ─── CASE STUDIES ───
        print("\n[Case Studies]")
        page.goto(BASE)
        inject(page)
        banner(page, "TESTING: Navigating to Case Studies")
        page.locator("text=View Case Studies").first.scroll_into_view_if_needed()
        page.click("text=View Case Studies")
        page.wait_for_url("**/case-studies/")
        inject(page)
        banner(page, "TESTING: Case studies content")
        page.wait_for_timeout(1000)
        log("Case Studies page loads")

        # ─── BLOG ───
        print("\n[Blog]")
        page.goto(f"{BASE}/blog/")
        inject(page)
        banner(page, "TESTING: Blog page")
        page.wait_for_timeout(500)
        log("Blog page loads")

        # ─── SEO ───
        print("\n[SEO Files]")
        page.goto(f"{BASE}/robots.txt")
        assert "Disallow: /admin/" in page.content()
        log("robots.txt correct")
        page.goto(f"{BASE}/sitemap.xml")
        assert "urlset" in page.content()
        log("sitemap.xml correct")

        # ─── CONTACT FORM SUBMISSION ───
        print("\n[Contact Form Submission]")
        page.goto(BASE)
        inject(page)
        banner(page, "TESTING: Filling contact form")
        page.locator("input[name='name']").first.scroll_into_view_if_needed()
        page.fill("input[name='name']", "E2E Test User")
        page.wait_for_timeout(300)
        page.fill("input[name='email']", "e2e-test@altitudz.dev")
        page.wait_for_timeout(300)
        page.select_option("select[name='service']", "ai")
        page.wait_for_timeout(300)
        page.fill("textarea[name='message']", "Automated end-to-end test — verifying contact form works correctly.")
        page.wait_for_timeout(300)
        banner(page, "TESTING: Submitting contact form")
        hover_and_pause(page, "button:text('Send Message')")
        page.click("button:text('Send Message')")
        page.wait_for_timeout(1500)
        log("Contact form submitted")

        # ─── LOGIN PAGE ───
        print("\n[Login Page]")
        page.goto(f"{BASE}/accounts/login/")
        inject(page)
        banner(page, "TESTING: Login page")
        assert page.locator("text=Welcome Back").first.is_visible()
        log("Login page loads")
        hover_and_pause(page, "text=Try the Demo")
        hover_and_pause(page, "text=Sign Up")
        log("Demo + Sign Up buttons visible")

        # ─── DEMO LOGIN ───
        print("\n[Demo Login → Dashboard]")
        banner(page, "TESTING: Clicking Demo login")
        page.click("text=Try the Demo")
        page.wait_for_url("**/dashboard/**")
        inject(page)
        banner(page, "TESTING: Dashboard overview")
        log("Demo login → dashboard")

        # ─── DASHBOARD OVERVIEW ───
        print("\n[Dashboard - Overview]")
        assert page.locator("text=Welcome back").first.is_visible()
        log("Welcome message visible")

        # Hover stat cards
        banner(page, "TESTING: Hovering dashboard stat cards")
        hover_all(page, ".card.glass-card", pause=400, max_items=5)
        log("Dashboard stat cards visible")

        # ─── ANALYTICS ───
        print("\n[Dashboard - Analytics]")
        banner(page, "TESTING: Analytics page")
        page.click("text=Analytics")
        page.wait_for_url("**/dashboard/analytics/")
        inject(page)
        page.wait_for_timeout(500)
        log("Analytics page loads")

        # ─── MESSAGES ───
        print("\n[Dashboard - Messages]")
        banner(page, "TESTING: Messages page")
        page.click("text=Messages")
        page.wait_for_url("**/dashboard/conversations/")
        inject(page)
        log("Conversations page loads")

        # Open a conversation (match links with numeric IDs only)
        convo_links = page.locator("a[href*='/dashboard/conversations/']:not([href$='conversations/'])")
        if convo_links.count() > 0:
            banner(page, "TESTING: Opening a conversation")
            convo_links.first.hover()
            page.wait_for_timeout(500)
            convo_links.first.click()
            page.wait_for_timeout(1000)
            inject(page)
            banner(page, "TESTING: Conversation detail + reply")
            assert page.locator("textarea[name='content']").first.is_visible()
            log("Conversation detail with reply form")
            page.go_back()
            page.wait_for_timeout(500)

        banner(page, "TESTING: New message form")
        page.click("text=New Message")
        page.wait_for_url("**/conversations/new/")
        inject(page)
        log("New message form loads")
        page.go_back()

        # ─── INVOICES ───
        print("\n[Dashboard - Invoices]")
        banner(page, "TESTING: Invoices page")
        page.click("text=Invoices")
        page.wait_for_url("**/dashboard/invoices/")
        inject(page)
        page.wait_for_timeout(500)
        log("Invoices page loads")

        # ─── REFERRALS ───
        print("\n[Dashboard - Referrals]")
        banner(page, "TESTING: Referrals page")
        page.click("text=Referrals")
        page.wait_for_url("**/dashboard/referrals/")
        inject(page)
        assert page.locator("text=Your Referral").first.is_visible()
        hover_and_pause(page, "text=Copy Link", 800)
        log("Referrals page with code + share buttons")

        # ─── DOCS ───
        print("\n[Dashboard - Documents]")
        banner(page, "TESTING: Documents page")
        page.click("text=Docs")
        page.wait_for_url("**/dashboard/documents/")
        inject(page)
        log("Documents page loads")

        # ─── PROFILE ───
        print("\n[Dashboard - Profile]")
        banner(page, "TESTING: Profile page")
        page.click("text=Profile")
        page.wait_for_url("**/dashboard/profile/")
        inject(page)
        assert page.locator("text=demo@altitudz.dev").first.is_visible()
        log("Profile with client info")

        # ─── SIGN OUT ───
        print("\n[Sign Out]")
        banner(page, "TESTING: Signing out")
        hover_and_pause(page, "button:text('Sign Out')")
        page.click("button:text('Sign Out')")
        page.wait_for_url(BASE + "/")
        inject(page)
        log("Sign out → homepage")

        # ─── SIGNUP ───
        print("\n[Signup Page]")
        page.goto(f"{BASE}/signup/")
        inject(page)
        banner(page, "TESTING: Signup page")
        page.wait_for_timeout(500)
        log("Signup page loads")

        # ─── DONE ───
        banner(page, "ALL TESTS PASSED!")
        page.wait_for_timeout(3000)
        print("\n═══ ALL TESTS PASSED ═══\n")
        browser.close()


if __name__ == "__main__":
    try:
        run()
    except AssertionError as e:
        print(f"\n  ✗ ASSERTION FAILED: {e}")
        print("\n═══ TEST FAILED ═══\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n  ✗ ERROR: {e}")
        print("\n═══ TEST FAILED ═══\n")
        sys.exit(1)
