"""Build the interior painting landing page (/lp/) and the global thank you page (/thanks/).
Usage: python build_lp.py   (business data, GTM and content flags come from site_config.py)
Copy follows MRR_PAINTING_LP_BRIEFING_COPY_REFERENCIAS_V1_1 (section 5), lightly edited:
no dashes, no semicolons, Title Case headings and buttons."""
import os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from site_config import (SITE_URL, PRODUCTION, V, WEB3FORMS_LP, GTM_HEAD, GTM_BODY, PHONE, PHONE_T, EMAIL,
                         BASE_CITY, FLAGS, LOCALITIES, REVIEWS)

e = html.escape
ESTIMATE = 'Free Estimate' if FLAGS['free_estimate'] else 'Estimate'

ICON = {
    'arrow': '<path d="M4.5 12h15M13.5 6l6 6-6 6"/>',
    'phone': '<path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'pin': '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    'roller': '<rect x="3.5" y="4" width="13" height="5.5" rx="1.5"/><path d="M16.5 6.75H20v5.5h-8v2.75"/><rect x="10" y="15" width="4" height="5.5" rx="1"/>',
    'door': '<rect x="6" y="3.5" width="12" height="17" rx="1"/><path d="M3.5 20.5h17M9 7h6v4.5H9z"/><circle cx="15.2" cy="14" r=".9" fill="currentColor" stroke="none"/>',
    'cabinet': '<rect x="3.5" y="4" width="17" height="16" rx="1.5"/><path d="M12 4v16M9.5 10.5v3M14.5 10.5v3"/>',
    'stairs': '<path d="M3.5 20.5h4.5v-4h4v-4h4v-4h4.5"/><path d="M3.5 20.5v-3.5"/>',
    'trowel': '<path d="M3.5 18h11.5l3-6.5H6.5z"/><path d="M13.5 11.5V8.2a2.2 2.2 0 0 1 2.2-2.2H20"/>',
    'scraper': '<path d="M4 20l6.5-6.5"/><path d="M8.5 15.5l7-7 3 3-7 7z"/><path d="M14 4.5l5.5 5.5"/>',
}


def icon(name, cls=''):
    sw = '2.25' if name == 'check' else '1.75'
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON[name]}</svg>')


ARROW = icon('arrow')


def btn(label, href, variant='light', extra='', arrow=ARROW):
    return (f'<a class="btn btn--{variant}" href="{href}"{extra}><span class="btn__label">{label}</span>'
            f'<span class="btn__arrow">{arrow}</span></a>')


def call_btn(label, variant='ghost', loc=''):
    return btn(label, f'tel:{PHONE_T}', variant, f' data-loc="{loc}"' if loc else '', icon('phone'))


def head(title, desc, path, robots, extra=''):
    canonical = f'<link rel="canonical" href="{SITE_URL}{path}">\n' if PRODUCTION else ''
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
{GTM_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
{canonical}<meta name="theme-color" content="#0B0F2E">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MRR Painting Services">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}/assets/img/lp-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/logo/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/icons/favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/assets/logo/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/hanken-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-serif-italic-latin.woff2" as="font" type="font/woff2" crossorigin>
{extra}<link rel="stylesheet" href="/css/styles.css?v={V}">
<link rel="stylesheet" href="/lp/lp.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
</head>'''


def bar(cta=True):
    cta_html = f'\n      {btn("Request an " + ESTIMATE, "#estimate", "light", " data-to-form")}' if cta else ''
    return f'''    <div class="lpbar">
      <img class="lpbar__logo" src="/assets/logo/mrr-badge-white.svg" alt="MRR Painting Services" width="66" height="49">
      <span class="lpbar__spacer"></span>
      <a class="lpbar__phone" href="tel:{PHONE_T}" data-loc="header">{icon('phone')}<span><small>Call Now</small><strong>{PHONE}</strong></span></a>{cta_html}
    </div>'''


SERVICE_OPTIONS = [
    ('whole_home_interior', 'Whole-Home Interior Painting'),
    ('rooms', 'One or More Rooms'),
    ('walls_ceilings', 'Walls & Ceilings'),
    ('trim_doors_stairs', 'Trim, Doors or Staircases'),
    ('cabinets', 'Cabinet Painting'),
    ('prep_removal', 'Surface Preparation / Removal'),
    ('not_sure', 'Not Sure Yet / Other Interior Project'),
]
TIMELINE_OPTIONS = [
    ('asap', 'As Soon as Possible'),
    ('within_30', 'Within 30 Days'),
    ('one_three', 'Within 1 to 3 Months'),
    ('planning', 'Just Planning / Not Sure Yet'),
]
HIDDEN = ['page', 'submission_id', 'started_at', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_content',
          'utm_term', 'gclid', 'gbraid', 'wbraid', 'landing_page', 'referrer_host']


def field(p, name, label, control, opt=False):
    o = ' <span class="opt">(optional)</span>' if opt else ''
    return f'''        <div class="field">
          <label for="{p}-{name}">{label}{o}</label>
          {control}
          <p class="field__err" id="{p}-{name}-err" data-err="{name}"></p>
        </div>'''


def lead_form(p, form_id, anchor, title, intro):
    def inp(name, typ, ac, extra=''):
        return (f'<input id="{p}-{name}" name="{name}" type="{typ}" autocomplete="{ac}" required '
                f'aria-describedby="{p}-{name}-err"{extra}>')

    def sel(name, ph, opts):
        o = ''.join(f'<option value="{v}">{e(t)}</option>' for v, t in opts)
        return (f'<select id="{p}-{name}" name="{name}" required aria-describedby="{p}-{name}-err">'
                f'<option value="">{ph}</option>{o}</select>')

    hidden = ''.join(f'<input type="hidden" name="{h}" value="">' for h in HIDDEN)
    details = (f'<textarea id="{p}-project_details" name="project_details" rows="2" maxlength="2000" '
               f'aria-describedby="{p}-project_details-err"></textarea>')
    return f'''      <form class="lpform" id="{anchor}" action="/api/lead.php" method="post" novalidate data-lead-form data-form-id="{form_id}" data-w3f="{WEB3FORMS_LP}" aria-labelledby="{p}-title">
        <h2 class="lpform__title" id="{p}-title">{title}</h2>
        <p class="lpform__intro">{intro}</p>
        <div class="lpform__progress" data-progress hidden>
          <p aria-hidden="true" data-progress-label>Step 1 of 2 · Your Project</p>
          <div class="lpform__bars" aria-hidden="true"><span class="is-done"></span><span></span></div>
        </div>
        <input type="hidden" name="form_id" value="{form_id}">{hidden}
        <div class="hp" aria-hidden="true"><label>Leave this field empty <input type="text" name="company_website" tabindex="-1" autocomplete="off"></label></div>
        <fieldset class="lpform__step" data-step="1">
          <legend class="sr-only">Step 1 of 2: Your Project</legend>
{field(p, 'service', 'What would you like to have painted?', sel('service', 'Select a service', SERVICE_OPTIONS))}
{field(p, 'timeline', 'When would you like to start?', sel('timeline', 'Select a timeframe', TIMELINE_OPTIONS))}
{field(p, 'zip_code', 'Project ZIP Code', inp('zip_code', 'text', 'postal-code', ' inputmode="numeric" maxlength="5"'))}
          <button class="btn btn--ink btn--block" type="button" data-next hidden><span class="btn__label">Continue</span><span class="btn__arrow">{ARROW}</span></button>
          <p class="lpform__quick" data-next-note hidden>Step 2 is just your contact details.</p>
        </fieldset>
        <fieldset class="lpform__step" data-step="2">
          <legend class="sr-only">Step 2 of 2: Your Contact Details</legend>
          <div class="row2">
{field(p, 'full_name', 'Full Name', inp('full_name', 'text', 'name', ' maxlength="100"'))}
{field(p, 'phone', 'Phone Number', inp('phone', 'tel', 'tel', ' inputmode="tel" maxlength="20"'))}
          </div>
{field(p, 'email', 'Email Address', inp('email', 'email', 'email', ' maxlength="254"'))}
{field(p, 'project_details', 'Anything else we should know?', details, opt=True)}
          <button class="btn btn--ink btn--block" type="submit"><span class="btn__label">Request My {ESTIMATE}</span><span class="btn__arrow">{ARROW}</span></button>
          <button class="lpform__back" type="button" data-back hidden>Back to Step 1</button>
          <p class="lpform__status" data-status role="alert" hidden></p>
          <p class="lpform__fine">By submitting this form, you agree that MRR Painting Services may contact you regarding your painting estimate. Please review our <a href="/privacy-policy">Privacy Policy</a>.</p>
        </fieldset>
        <p class="sr-only" aria-live="polite" data-live></p>
      </form>'''


WATERMARK = '<img class="watermark" src="/assets/logo/mrr-badge-white.svg" alt="" aria-hidden="true" width="760" height="563" loading="lazy">'

FOOTER = f'''<footer class="frame">
  <div class="panel panel--ink lpfoot">
    {WATERMARK}
    <div class="lpfoot__top">
      <div class="lpfoot__brand">
        <img src="/assets/logo/mrr-badge-white.svg" alt="MRR Painting Services" width="96" height="71" loading="lazy">
        <p><strong>MRR Painting Services</strong><br>Residential Interior Painting<br><span class="nw">Cape Cod, Massachusetts</span><br>Based in {BASE_CITY}</p>
      </div>
      <div class="lpfoot__contact">
        <a href="tel:{PHONE_T}" data-loc="footer">Phone: {PHONE}</a>
        <a href="mailto:{EMAIL}">Email: {EMAIL}</a>
      </div>
    </div>
    <div class="footer__bottom mono">
      <span>© 2026 MRR Painting Services. All rights reserved.</span>
      <span class="footer__legal"><a href="/privacy-policy">Privacy Policy</a><a href="/terms-of-use">Terms of Use</a></span>
    </div>
  </div>
</footer>'''


def svc(icon_name, title, text):
    return f'''        <li class="svccard">
          <h3><span class="svccard__icon">{icon(icon_name)}</span>{title}</h3>
          <p>{text}</p>
        </li>'''


def diff(title, text):
    return f'''          <li><h3>{icon('check')}{title}</h3><p>{text}</p></li>'''


def shot(src, alt, caption):
    return f'''        <figure>
          <img src="/assets/img/{src}" width="960" height="1200" alt="{e(alt)}" loading="lazy" decoding="async">
          <figcaption><span>{caption}</span></figcaption>
        </figure>'''


def qa(q, a):
    return f'''          <details>
            <summary>{q}<span class="faq__icon" aria-hidden="true">{icon('plus')}</span></summary>
            <p>{a}</p>
          </details>'''


FAQ = [
    ('How much does interior painting cost on Cape Cod?',
     'The cost depends on the number and size of rooms, the condition of the surfaces, the amount of preparation needed and details such as ceilings, trim and doors. Request an estimate so we can review your specific project.'),
    ('How long will my interior painting project take?',
     'Timing depends on the size of your project, the surfaces being painted and the preparation required. We’ll discuss the expected schedule with you before the work begins.'),
    ('What is included in an interior painting estimate?',
     'Your estimate is based on the agreed painting scope, including the surfaces to be painted, preparation and other project specific requirements. We’ll review the details with you so you know exactly what is included.'),
    ('Do I need to move my furniture before painting?',
     'We’ll discuss furniture, floor protection and access to the rooms before starting. Depending on the project, some belongings may need to be moved or cleared in advance.'),
    ('What type of paint do you use?',
     'Benjamin Moore is a brand we frequently use. We’ll discuss paint choices and finishes based on the surfaces, the needs of your home and the agreed project scope.'),
    ('Can you paint my kitchen cabinets, trim and doors?',
     'Yes. Cabinet painting, trim and door painting can be part of your interior project. We’ll review the existing surfaces and confirm the right scope before providing an estimate.'),
    ('Can you work on my Cape Cod vacation home if I live elsewhere?',
     'Yes. Tell us about the property’s location, access and your preferred schedule, and we can discuss how to coordinate the estimate and the project while you’re away.'),
    ('Do you paint interiors during the winter?',
     'Interior painting can be planned during the colder months when conditions are suitable. Contact us to discuss your project and current scheduling availability.'),
]
if FLAGS['licensed_insured']:
    FAQ.append(('Are you licensed and insured?',
                'Yes. MRR Painting Services carries applicable licensing or registration and insurance for its work. Contact us if you would like to discuss our credentials before scheduling your project.'))

TRUST = [('20+ Years', 'Painting experience'), ('Since 2015', 'Established business'),
         ('Cape Cod, MA', 'Locally based'), ('Detailed Estimates', 'Clear project scope')]
if FLAGS['licensed_insured']:
    TRUST.append(('Licensed & Insured', 'Documents on request'))

towns = ''
if FLAGS['show_localities']:
    towns = '\n          <ul class="towns" aria-label="Towns we serve">' + ''.join(f'<li>{e(t)}</li>' for t in LOCALITIES) + '</ul>'

reviews = ''
if REVIEWS:
    cards = ''.join(f'''
        <figure class="rcard"><blockquote>“{e(r['text'])}”</blockquote><figcaption>{e(r['author'])} · {e(r.get('source', 'Google'))}</figcaption></figure>''' for r in REVIEWS[:3])
    reviews = f'''
  <section class="frame" aria-labelledby="reviews-title">
    <div class="panel panel--fog">
      <div class="inner section">
        <div class="shead"><span class="eyebrow">Customer Reviews</span><h2 class="h2" id="reviews-title">What Our Customers Say</h2>
        <p class="lede">Read about the experiences of homeowners who have worked with MRR Painting Services.</p></div>
        <div class="reviews">{cards}
        </div>
      </div>
    </div>
  </section>'''

HERO_PRELOAD = ('<link rel="preload" as="image" href="/assets/img/lp-hero-hall-wainscoting.webp" '
                'imagesrcset="/assets/img/lp-hero-hall-wainscoting-900.webp 900w, /assets/img/lp-hero-hall-wainscoting.webp 1600w" '
                'imagesizes="100vw" fetchpriority="high">\n')

lp = f'''{head('Interior House Painting in Cape Cod, MA | MRR Painting',
               "Refresh your Cape Cod home's interior with MRR Painting Services. Experienced painters, careful preparation and detailed estimates. Request your estimate today.",
               '/lp/', 'index, follow', HERO_PRELOAD)}
<body class="lp" data-page-type="service_landing_page">
{GTM_BODY}
<a class="skip" href="#main">Skip to content</a>

<header class="frame" id="top">
  <div class="panel lphero" data-hero>
    <div class="lphero__media">
      <img src="/assets/img/lp-hero-hall-wainscoting.webp" srcset="/assets/img/lp-hero-hall-wainscoting-900.webp 900w, /assets/img/lp-hero-hall-wainscoting.webp 1600w" sizes="100vw" width="1600" height="1000" alt="MRR painter brushing white wainscoting in a bright interior hallway" fetchpriority="high">
    </div>
{bar()}
    <div class="lphero__body">
      <div>
        <p class="eyebrow">Locally Based in {BASE_CITY}</p>
        <h1 class="display">Professional Interior House Painting in <em>Cape Cod, MA</em></h1>
        <p class="lphero__sub">Give your home a fresh, beautifully finished interior with experienced painters who take the time to prepare surfaces, protect your home and keep the work organized from start to finish.</p>
        <ul class="ticks">
          <li>{icon('check')}20+ Years of Painting Experience</li>
          <li>{icon('check')}Careful Preparation &amp; Home Protection</li>
          <li>{icon('check')}Clear, Detailed Estimates</li>
        </ul>
        <div class="hero__actions">
          {btn('Request Your ' + ESTIMATE, '#estimate', 'light', ' data-to-form')}
          {call_btn('Call Now ' + PHONE, 'ghost', 'hero')}
        </div>
        <p class="lphero__micro">Tell us about your project, and we’ll be in touch to discuss the next steps.</p>
      </div>
{lead_form('h', 'interior_painting_hero', 'estimate', 'Request Your Interior Painting ' + ESTIMATE, 'Tell us what you’re looking to paint. We’ll contact you to discuss your project and estimate.')}
    </div>
  </div>
</header>

<main id="main">
  <div class="frame">
    <ul class="trust" aria-label="Why homeowners choose MRR">
{''.join(f"""      <li><strong>{e(a)}</strong><span>{e(b)}</span></li>
""" for a, b in TRUST)}    </ul>
  </div>

  <section class="frame" aria-labelledby="services-title">
    <div class="panel panel--paper">
      <div class="inner section">
        <div class="shead">
          <span class="eyebrow">Interior Painting Services</span>
          <h2 class="h2" id="services-title">From a Fresh Coat in One Room to a <em>Complete Interior Repaint</em></h2>
          <p class="lede">Whether you’re updating your living spaces or planning a larger home refresh, we can help you define the right painting scope for your property.</p>
        </div>
        <ul class="svcgrid">
{svc('roller', 'Walls &amp; Ceilings', 'Refresh living rooms, bedrooms, kitchens, hallways and other interior spaces with smooth, even finishes.')}
{svc('door', 'Trim &amp; Door Painting', 'Bring a crisp, clean look to your baseboards, moldings, interior doors and other painted details.')}
{svc('cabinet', 'Cabinet Painting', 'Update the look of your kitchen or bathroom cabinets with a fresh painted finish. Ask us whether painting is the right option for your existing cabinets.')}
{svc('stairs', 'Staircase Painting', 'Refresh painted stairway surfaces and details for a more cohesive look throughout your home.')}
{svc('trowel', 'Skim Coating', 'Improve uneven wall surfaces as part of your interior painting project, with preparation based on the condition of the existing finish.')}
{svc('scraper', 'Popcorn Ceiling &amp; Wallpaper Removal', 'Discuss removal of outdated textures or wallpaper before repainting. We’ll review the surface and project requirements before confirming the scope.')}
        </ul>
        <div class="cta-row">
          {btn('Let’s Discuss Your Painting Project', '#estimate', 'ink', ' data-to-form')}
        </div>
      </div>
    </div>
  </section>

  <section class="frame" aria-labelledby="why-title">
    <div class="panel panel--ink on-dark">
      <div class="why">
        <div class="why__photo">
          <img src="/assets/img/lp-why-railing-spray.webp" width="900" height="1200" alt="MRR painter in protective gear spraying white stair railings, with the edges masked in blue tape" loading="lazy" decoding="async">
        </div>
        <div class="why__text">
          <span class="eyebrow">Why MRR Painting Services</span>
          <h2 class="h2" id="why-title">Your Home Deserves More Than Just a <em>Fresh Coat of Paint</em></h2>
          <p>A great paint job starts long before the first coat. Since 2015, MRR Painting Services has focused on quality workmanship, organized projects and clear communication. We understand that you’re trusting us with one of your most valuable investments: your home.</p>
          <ul class="diffs">
{diff('Careful Surface Preparation', 'We review the condition of your walls, ceilings and painted details so the necessary preparation can be included in your estimate.')}
{diff('Respect for Your Home', 'We plan protection for furniture, flooring and surrounding areas, keeping your home and belongings in mind throughout the project.')}
{diff('Clean, Detailed Finishes', 'We pay attention to the details that make a difference, from even wall coverage to clean lines around trim and doors.')}
{diff('Clear Scope &amp; Communication', 'We discuss the work, expected schedule and estimate before the project begins, so you know what to expect.')}
          </ul>
          {btn('Request Your ' + ESTIMATE, '#estimate', 'light', ' data-to-form')}
        </div>
      </div>
    </div>
  </section>

  <section class="frame" aria-labelledby="work-title">
    <div class="panel panel--paper">
      <div class="inner section">
        <div class="shead">
          <span class="eyebrow">Our Work</span>
          <h2 class="h2" id="work-title">See the Difference in <em>the Details</em></h2>
          <p class="lede">Real photos from MRR interior projects, from careful preparation to the final coat.</p>
        </div>
        <div class="gallery">
{shot('lp-work-wainscoting-baseboard.webp', 'MRR painter brushing paint along a baseboard below white wainscoting', 'Wainscoting &amp; Baseboards')}
{shot('lp-work-trim-brushwork.webp', 'Close view of a brush cutting a clean line along white interior trim', 'Trim Brushwork')}
{shot('lp-work-interior-staircase.webp', 'Interior staircase with wood treads and freshly painted white walls, protected with plastic during the work', 'Interior Staircase')}
{shot('lp-work-open-staircase.webp', 'Open staircase with white risers and wood treads', 'Open Staircase')}
        </div>
        <div class="cta-row">
          {btn('Get Started on Your Painting Project', '#estimate-bottom', 'ink', ' data-to-form')}
        </div>
      </div>
    </div>
  </section>
{reviews}
  <section class="frame" aria-labelledby="process-title">
    <div class="panel panel--fog">
      <div class="inner section">
        <div class="shead">
          <span class="eyebrow">How It Works</span>
          <h2 class="h2" id="process-title">Getting Your Interior Painting Project Started <em>Is Simple</em></h2>
        </div>
        <ol class="steps">
          <li class="step"><span class="step__n" aria-hidden="true">01</span><h3 class="step__t">Tell Us About Your Project</h3><p class="step__p">Send us a few details about your home, the spaces you want painted and your preferred timing.</p></li>
          <li class="step step--navy"><span class="step__n" aria-hidden="true">02</span><h3 class="step__t">Review Your Estimate</h3><p class="step__p">We’ll discuss the scope, arrange a visit when needed and prepare an estimate based on your project.</p></li>
          <li class="step step--signal"><span class="step__n" aria-hidden="true">03</span><h3 class="step__t">Plan Your Painting Project</h3><p class="step__p">Once the scope and estimate are agreed upon, we’ll coordinate scheduling and prepare for the work.</p></li>
        </ol>
        <div class="cta-row">
          {btn('Request Your ' + ESTIMATE, '#estimate-bottom', 'ink', ' data-to-form')}
        </div>
      </div>
    </div>
  </section>

  <section class="frame" aria-labelledby="area-title">
    <div class="panel panel--paper">
      <div class="inner section">
        <div class="area">
          <div class="area__text">
            <span class="eyebrow">Local Cape Cod Painters</span>
            <h2 class="h2" id="area-title">Interior Painting for Homes <em>Across Cape Cod</em></h2>
            <p>Based in South Yarmouth, MRR Painting Services works with Cape Cod homeowners who want to refresh their interiors and maintain their properties. Whether you live here year round or own a seasonal home, we’ll discuss your project, timing and how to coordinate the work.</p>{towns}
          </div>
          <div class="areacard">
            {WATERMARK}
            <h3><span class="areacard__pin">{icon('pin')}</span>Not Sure If We Serve Your Area?</h3>
            <p>Send us your ZIP code and we’ll confirm availability. Own a seasonal home and live elsewhere? Tell us about access and timing, and we’ll discuss how to coordinate the work.</p>
            {btn('Tell Us About Your Project', '#estimate-bottom', 'light', ' data-to-form')}
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="frame" aria-labelledby="faq-title">
    <div class="panel panel--paper">
      <div class="inner section">
        <div class="faqwrap">
          <div class="faqwrap__head">
            <span class="eyebrow">FAQ</span>
            <h2 class="h2" id="faq-title">Frequently Asked Questions About <em>Interior Painting</em></h2>
            <p>Have a question that isn’t covered here? Call us at <a href="tel:{PHONE_T}" data-loc="faq">{PHONE}</a>.</p>
          </div>
          <div class="faq">
{chr(10).join(qa(q, a) for q, a in FAQ)}
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="frame" aria-labelledby="final-title">
    <div class="panel panel--ink on-dark">
      {WATERMARK}
      <div class="final">
        <div class="final__text">
          <span class="eyebrow">Request Your {ESTIMATE}</span>
          <h2 class="h2" id="final-title">Ready to Refresh the Interior of <em>Your Home?</em></h2>
          <p>Tell us what you have in mind. We’ll discuss your painting project, help clarify the scope and guide you through the next steps toward an estimate.</p>
          <div class="hero__actions">{call_btn('Call ' + PHONE, 'ghost', 'final')}</div>
          <p class="final__contact"><span>Prefer email?</span><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
{lead_form('b', 'interior_painting_bottom', 'estimate-bottom', 'Let’s Talk About Your Painting Project', 'Share a few details below so we can contact you about your estimate.')}
      </div>
    </div>
  </section>
</main>

{FOOTER}

<nav class="mbar" aria-label="Quick contact" data-mbar>
  <a href="tel:{PHONE_T}" data-loc="mobile_bar">{icon('phone')}Call Now</a>
  <a class="is-primary" href="#estimate-bottom" data-to-form>Request an {ESTIMATE}</a>
</nav>

<script src="/js/track.js?v={V}" defer></script>
<script src="/lp/lp.js?v={V}" defer></script>
</body>
</html>
'''

thanks = f'''{head('Thank You | MRR Painting Services',
               'Thank you for contacting MRR Painting Services.', '/thanks/', 'noindex, follow')}
<body class="lp" data-page-type="thank_you">
{GTM_BODY}
<a class="skip" href="#main">Skip to content</a>
<main class="frame" id="main">
  <div class="panel thanks">
    {WATERMARK}
    <div class="lpbar">
      <a href="/" aria-label="MRR Painting Services, home"><img class="lpbar__logo" src="/assets/logo/mrr-badge-white.svg" alt="" width="66" height="49"></a>
      <span class="lpbar__spacer"></span>
      <a class="lpbar__phone" href="tel:{PHONE_T}" data-loc="thanks_header">{icon('phone')}<span><small>Call Now</small><strong>{PHONE}</strong></span></a>
    </div>
    <div class="thanks__body" data-thanks-ok hidden>
      <span class="thanks__mark">{icon('check')}</span>
      <h1 class="display">Thank You for Contacting <em>MRR Painting Services!</em></h1>
      <p>Your request has been received. Our team will review the details and contact you to discuss your project and the next steps.</p>
      <p>Have a question or need to share additional details? Give us a call.</p>
      <div class="hero__actions">
        {call_btn('Call Now ' + PHONE, 'light', 'thanks')}
        {btn('Back to Home', '/', 'ghost')}
      </div>
    </div>
    <div class="thanks__body" data-thanks-neutral>
      <h1 class="display">Talk to <em>MRR Painting Services</em></h1>
      <p>Have a question about a painting project or need to share more details? Give us a call and our team will help.</p>
      <div class="hero__actions">
        {call_btn('Call Now ' + PHONE, 'light', 'thanks_neutral')}
        {btn('Back to Home', '/', 'ghost')}
      </div>
    </div>
  </div>
</main>
<script>
/* Show the confirmation only right after a real, server confirmed request. A reload or a direct visit shows the neutral version and never counts a conversion. */
(function () {{
  var ok = false;
  try {{ ok = sessionStorage.getItem('mrr_thanks') === '1'; sessionStorage.removeItem('mrr_thanks'); }} catch (e) {{}}
  if (!ok) return;
  document.querySelector('[data-thanks-ok]').hidden = false;
  document.querySelector('[data-thanks-neutral]').hidden = true;
}})();
</script>
<script src="/js/track.js?v={V}" defer></script>
</body>
</html>
'''

for rel, doc in [('lp/index.html', lp), ('thanks/index.html', thanks)]:
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)
    print('wrote', rel, len(doc))
