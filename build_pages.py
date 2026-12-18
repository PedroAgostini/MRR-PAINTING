"""Build the inner pages of the MRR site (404, privacy, terms, contact card) and the vCard.
Usage: python build_pages.py   (writes next to this file, the repo root)"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from site_config import SITE_URL as D, V, PHONE, PHONE_T, EMAIL, INSTA, GOOGLE, FACEBOOK, GTM_HEAD, GTM_BODY

SITE = sys.argv[1] if len(sys.argv) > 1 else HERE
HOST = D.replace('https://', '')
UPDATED = 'December 11, 2026'
# Facebook: set FACEBOOK in site_config.py and rebuild to show it on /redirect.

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12h15M13.5 6l6 6-6 6"/></symbol>
  <symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/></symbol>
  <symbol id="i-text" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 5.5h15v10h-8l-4.5 4v-4H4.5z"/><path d="M8.5 9.5h7M8.5 12.5h4.5"/></symbol>
  <symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"><path d="M4 8h16M4 16h16"/></symbol>
  <symbol id="i-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></symbol>
  <symbol id="i-insta" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="M4 7.5l8 5.5 8-5.5"/></symbol>
  <symbol id="i-globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.5 5.4 3.5 8.5s-1.1 5.9-3.5 8.5c-2.4-2.6-3.5-5.4-3.5-8.5S9.6 6.1 12 3.5z"/></symbol>
  <symbol id="i-fb" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 20.5v-7h2.6l.4-3h-3V8.7c0-.9.3-1.5 1.6-1.5h1.5V4.6a20 20 0 0 0-2.3-.1c-2.3 0-3.8 1.4-3.8 3.9v2.1H9v3h2.5v7"/></symbol>
  <symbol id="i-contact" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="8.5" r="3.5"/><path d="M3.5 19.5c.8-3.3 3.4-5 6.5-5s5.7 1.7 6.5 5M18.5 8v6M15.5 11h6"/></symbol>
</svg>'''

ARROW = '<svg aria-hidden="true"><use href="#i-arrow"/></svg>'


def head(title, desc, path, robots='index, follow', ld=None):
    url = D + path
    ld_block = ''
    if ld:
        ld_block = '<script type="application/ld+json">\n' + json.dumps(ld, indent=2, ensure_ascii=False) + '\n</script>\n'
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
{GTM_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0B0F2E">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MRR Painting Services">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{D}/assets/img/og-image.jpg">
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
<link rel="stylesheet" href="/css/styles.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
{ld_block}</head>'''


def webpage_ld(path, name, desc):
    return {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": D + path + "#webpage", "url": D + path, "name": name,
             "description": desc, "inLanguage": "en-US", "isPartOf": {"@id": D + "/#website"},
             "about": {"@id": D + "/#business"}, "dateModified": "2026-12-11"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": D + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": D + path}]}
        ]
    }


NAV = f'''    <nav class="nav" aria-label="Primary">
      <a class="nav__brand" href="/" aria-label="MRR Painting Services, home">
        <img src="/assets/logo/mrr-badge-white.svg" alt="" width="58" height="43">
      </a>
      <div class="nav__links">
        <a href="/#services">Services</a>
        <a href="/#work">Our work</a>
        <a href="/#reviews">Reviews</a>
        <a href="/#about">About</a>
        <a href="/#faq">FAQ</a>
      </div>
      <span class="nav__spacer"></span>
      <a class="nav__phone" href="tel:{PHONE_T}" aria-label="Call {PHONE}"><svg aria-hidden="true"><use href="#i-phone"/></svg><span class="t">{PHONE}</span></a>
      <a class="btn btn--light" href="/#estimate"><span class="btn__label">Start Your Project</span><span class="btn__arrow">{ARROW}</span></a>
      <button class="nav__menu" type="button" aria-expanded="false" aria-controls="drawer" data-menu><svg aria-hidden="true"><use href="#i-menu"/></svg><span class="sr-only">Open menu</span></button>
    </nav>'''

DRAWER = f'''<div class="drawer" id="drawer" data-drawer aria-hidden="true">
  <button class="drawer__close" type="button" data-menu-close><svg aria-hidden="true"><use href="#i-close"/></svg><span class="sr-only">Close menu</span></button>
  <a class="drawer__link" href="/#services">Services</a>
  <a class="drawer__link" href="/#work">Our work</a>
  <a class="drawer__link" href="/#reviews">Reviews</a>
  <a class="drawer__link" href="/#about">About</a>
  <a class="drawer__link" href="/#faq">FAQ</a>
  <a class="btn btn--light" href="/#estimate"><span class="btn__label">Start Your Project</span><span class="btn__arrow">{ARROW}</span></a>
</div>'''

FOOTER = f'''<footer class="frame">
  <div class="panel panel--ink footer">
    <img class="watermark" src="/assets/logo/mrr-badge-white.svg" alt="" aria-hidden="true" width="760" height="563" loading="lazy">
    <div class="footer__top">
      <div class="footer__brand">
        <img src="/assets/logo/mrr-badge-white.svg" alt="MRR Painting Services" width="104" height="77" loading="lazy">
        <p>Interior, exterior and specialty painting for homes and businesses across Cape Cod. Licensed and insured since 2015.</p>
      </div>
      <nav aria-label="Services">
        <h2 class="sr-only">Services</h2>
        <ul>
          <li><a href="/#services">Interior painting</a></li>
          <li><a href="/#services">Exterior painting</a></li>
          <li><a href="/#services">Cabinet &amp; door painting</a></li>
          <li><a href="/#services">Wall &amp; ceiling restoration</a></li>
          <li><a href="/#services">Commercial painting</a></li>
        </ul>
      </nav>
      <nav aria-label="Company">
        <h2 class="sr-only">Company</h2>
        <ul>
          <li><a href="/#about">About MRR</a></li>
          <li><a href="/#work">Our work</a></li>
          <li><a href="/#reviews">Reviews</a></li>
          <li><a href="/#faq">FAQ</a></li>
        </ul>
      </nav>
      <div>
        <h2 class="sr-only">Contact</h2>
        <ul>
          <li><a href="tel:{PHONE_T}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">Email us</a></li>
          <li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></li>
          <li><a href="{GOOGLE}" target="_blank" rel="noopener">Google reviews</a></li>
          <li><span class="nw">Mon to Sat,</span> <span class="nw">7 AM to 5 PM</span></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom mono">
      <span>© 2026 MRR Painting Services</span>
      <span class="footer__legal"><a href="/privacy-policy">Privacy Policy</a><a href="/terms-of-use">Terms of Use</a></span>
      <span>Developed by <a href="https://eusouts.com.br/" target="_blank" rel="noopener">Eu Sou TS</a></span>
    </div>
  </div>
</footer>'''

MBAR = f'''<nav class="mbar" aria-label="Quick contact" data-mbar>
  <a href="tel:{PHONE_T}"><svg aria-hidden="true"><use href="#i-phone"/></svg>Call</a>
  <a href="sms:{PHONE_T}"><svg aria-hidden="true"><use href="#i-text"/></svg>Text</a>
  <a class="is-primary" href="/#estimate">Free Estimate</a>
</nav>'''

SCRIPTS = f'<script src="/js/track.js?v={V}" defer></script>\n<script src="/js/main.js?v={V}" defer></script>'


def page(path, title, desc, h1, lede, body, robots='index, follow', ld=True, actions=''):
    name = title.split(' | ')[0]
    return f'''{head(title, desc, path, robots, webpage_ld(path, name, desc) if ld else None)}
<body>
{GTM_BODY}
<a class="skip" href="#main">Skip to content</a>

{SPRITE}

<header class="frame" id="top">
  <div class="panel pagehead" data-hero>
{NAV}
    <img class="watermark" src="/assets/logo/mrr-badge-white.svg" alt="" aria-hidden="true" width="760" height="563">
    <h1 class="h2">{h1}</h1>
    <p class="lede">{lede}</p>{actions}
  </div>
</header>

{DRAWER}

<main id="main" class="frame">
  <div class="panel doc">
{body}
  </div>
</main>

{FOOTER}

{MBAR}

{SCRIPTS}
</body>
</html>
'''


CONTACT_BOX = f'''      <div class="doc__contact">
        <p><strong>MRR Painting Services</strong></p>
        <p>South Yarmouth, MA 02664</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p><a href="tel:{PHONE_T}">{PHONE}</a></p>
      </div>'''

PRIVACY = f'''    <div class="doc__body">
      <h2>Who We Are</h2>
      <p>This Privacy Policy explains how MRR Painting Services (&ldquo;MRR,&rdquo; &ldquo;we,&rdquo; &ldquo;us&rdquo;) handles personal information collected through {HOST} and when you call, text or email us. MRR is a painting company based in South Yarmouth, Massachusetts, serving Cape Cod.</p>

      <h2>Information You Give Us</h2>
      <p>When you request an estimate through our form, we collect what you type in:</p>
      <ul>
        <li>Your name, phone number and email address</li>
        <li>Your ZIP code and the services you are interested in</li>
        <li>Your project details, timeline and how you prefer to be contacted</li>
      </ul>
      <p>When you call, text or email us, we receive your phone number or email address and whatever you choose to share in the message.</p>

      <h2>Information Collected Automatically</h2>
      <p>Like every website, our hosting provider records basic technical data when you visit, such as your IP address, browser type, the pages requested and the date and time. These server logs keep the site running and secure.</p>
      <p>We use Google Tag Manager to load Google Analytics and Google Ads measurement on this site. These tools may set cookies and collect details such as the pages you visit, your device and browser, your approximate location and whether you reached us from an ad. We use this to learn which pages and ads bring people to us. We never send your name, phone number, email address, ZIP code or project details to these tools.</p>
      <p>When you arrive from an ad or a tagged link, the site keeps the campaign details for your visit (such as the source, the campaign name and the ad click ID) and sends them with your estimate request, so we know how you found us. Our fonts load from our own server. The estimate forms also keep small values in your browser to prevent repeat submissions and spam.</p>
      <p>You can block or delete cookies in your browser settings. You can also opt out of Google Analytics with Google&rsquo;s Analytics Opt-out Browser Add-on.</p>

      <h2>Third Party Services</h2>
      <p>A few parts of the site rely on outside providers, each with its own privacy policy:</p>
      <ul>
        <li><strong>Our website server</strong> receives the estimate requests sent from our service pages, keeps them securely and emails them to our team.</li>
        <li><strong>Web3Forms</strong> delivers estimate requests from the form on our home page to our inbox.</li>
        <li><strong>Google Tag Manager, Google Analytics and Google Ads</strong> measure visits and ad results.</li>
        <li><strong>Google Maps</strong> shows our service area in the contact section. Google may collect your IP address and set cookies when the map loads.</li>
        <li><strong>Gmail</strong> hosts our business email.</li>
        <li><strong>Hostinger</strong> hosts this website.</li>
      </ul>
      <p>Links to Instagram, Facebook and our Google reviews take you to those platforms, where their own policies apply.</p>

      <h2>How We Use Your Information</h2>
      <ul>
        <li>To reply to your request and schedule a walkthrough</li>
        <li>To prepare your written estimate and carry out the work you hire us for</li>
        <li>To keep basic records of the jobs we quote and complete</li>
        <li>To protect the site and the form from spam and abuse</li>
      </ul>
      <p>We do not send marketing newsletters. We contact you about your project only.</p>

      <h2>We Do Not Sell Your Information</h2>
      <p>We never sell, rent or trade your personal information. We share it only with the providers listed above, as needed to run the site and reply to you, or when the law requires it.</p>

      <h2>How Long We Keep It</h2>
      <p>We keep estimate requests and job records for as long as we need them to serve you and to meet our business, tax and legal obligations. After that we delete them.</p>

      <h2>Your Choices</h2>
      <p>You can ask us at any time to see, correct or delete the personal information we hold about you, or to stop contacting you. Email or call us and we will take care of it. We may keep some records when the law requires it.</p>

      <h2>Security</h2>
      <p>This site runs over an encrypted HTTPS connection and only our team reads your requests. No method of sending or storing data is perfectly secure, so please never send payment card numbers or other sensitive details through the form.</p>

      <h2>Children</h2>
      <p>This website is meant for adults arranging painting work. We do not knowingly collect information from children under 13.</p>

      <h2>Changes to This Policy</h2>
      <p>We may update this policy when our services or the law change. The date at the top of the page shows the latest version.</p>

      <h2>Contact Us</h2>
      <p>Questions about your privacy come straight to us:</p>
{CONTACT_BOX}
    </div>'''

TERMS = f'''    <div class="doc__body">
      <h2>Agreement to These Terms</h2>
      <p>These Terms of Use apply to {HOST} (the &ldquo;site&rdquo;), run by MRR Painting Services (&ldquo;MRR,&rdquo; &ldquo;we,&rdquo; &ldquo;us&rdquo;). By using the site you agree to these terms. If you do not agree, please do not use the site.</p>

      <h2>Information on This Site</h2>
      <p>The site describes our painting services in general terms. Service descriptions, timelines and answers to common questions are for information only and may change without notice. Some service photos are illustrative and do not show a specific MRR project.</p>

      <h2>Estimates and Quotes</h2>
      <p>Sending the estimate form does not create a contract. It asks us to contact you. Your price, scope and schedule are set only in the written estimate we give you after the walkthrough, and the work follows the agreement you accept for that job.</p>

      <h2>Service Area Checker</h2>
      <p>The ZIP code checker gives a quick answer about our usual service area. It is a guide, not a promise. We confirm whether we can take on each job when we talk with you.</p>

      <h2>Using the Site</h2>
      <p>You agree to use the site only for lawful purposes. You will not:</p>
      <ul>
        <li>Send false information or requests in someone else&rsquo;s name</li>
        <li>Send spam, malware or automated submissions through the form</li>
        <li>Try to disrupt, overload or gain unauthorized access to the site</li>
        <li>Copy the site&rsquo;s content for commercial use without our permission</li>
      </ul>

      <h2>Our Content</h2>
      <p>The MRR name, logo, text and project photos on this site belong to MRR Painting Services or are used with permission. You may share links to the site, but you may not reuse its content without written permission.</p>

      <h2>Links to Other Sites</h2>
      <p>The site links to services we do not control, such as Instagram, Facebook, Google and Google Maps. We are not responsible for their content or practices.</p>

      <h2>No Warranties</h2>
      <p>We work to keep the site accurate and available, but it is provided &ldquo;as is.&rdquo; We do not guarantee that it will always be free of errors or interruptions. Any warranty for painting work is stated in the written agreement for that job.</p>

      <h2>Limitation of Liability</h2>
      <p>To the fullest extent the law allows, MRR is not liable for indirect or consequential damages that come from using or being unable to use this site. Nothing in these terms limits rights you have under Massachusetts consumer protection law.</p>

      <h2>Privacy</h2>
      <p>Our <a href="/privacy-policy">Privacy Policy</a> explains how we handle the information you send us.</p>

      <h2>Governing Law</h2>
      <p>These terms are governed by the laws of the Commonwealth of Massachusetts.</p>

      <h2>Changes to These Terms</h2>
      <p>We may update these terms from time to time. The date at the top of the page shows the latest version. Using the site after a change means you accept the updated terms.</p>

      <h2>Contact Us</h2>
{CONTACT_BOX}
    </div>'''

LOST = '''    <div class="doc__body doc__body--wide">
      <h2>Where Most People Head Next</h2>
      <div class="lost">
        <a href="/#services"><strong>Our Services</strong><span>Interior, exterior, cabinets, walls, stairs and commercial work.</span></a>
        <a href="/#work"><strong>Our Work</strong><span>Photos from MRR job sites, from prep to the final coat.</span></a>
        <a href="/#faq"><strong>Common Questions</strong><span>Timelines, estimates and what every job includes.</span></a>
        <a href="/#estimate"><strong>Free Estimate</strong><span>Three short steps and we call you back.</span></a>
      </div>
    </div>'''

LOST_ACTIONS = f'''
    <div class="hero__actions">
      <a class="btn btn--light" href="/"><span class="btn__label">Back to the Home Page</span><span class="btn__arrow">{ARROW}</span></a>
      <a class="btn btn--ghost" href="tel:{PHONE_T}"><span class="btn__label">Call {PHONE}</span><span class="btn__arrow"><svg aria-hidden="true"><use href="#i-phone"/></svg></span></a>
    </div>'''

pages = {
    'privacy-policy.html': page('/privacy-policy', 'Privacy Policy | MRR Painting Services',
        'How MRR Painting Services collects, uses and protects the information you share through our website, phone, text and email.',
        'Privacy <em>Policy.</em>', f'Last updated {UPDATED}. Written in plain language so you know exactly what happens with your details.', PRIVACY),
    'terms-of-use.html': page('/terms-of-use', 'Terms of Use | MRR Painting Services',
        'The terms that apply when you use the MRR Painting Services website, request an estimate or check our service area.',
        'Terms of <em>Use.</em>', f'Last updated {UPDATED}. The simple rules for using this website and our estimate form.', TERMS),
    '404.html': page('/404', 'Page Not Found | MRR Painting Services',
        'The page you were looking for is not here. Head back to MRR Painting Services for house painting across Cape Cod.',
        'This Page Is <em>Not Here.</em>', 'The link may be old or mistyped. The rest of the site is right where we left it.', LOST,
        robots='noindex, follow', ld=False, actions=LOST_ACTIONS),
}

# Contact card
if FACEBOOK:
    fb_item = f'''    <li><a href="{FACEBOOK}" target="_blank" rel="noopener"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-fb"/></svg></span><span class="bcard__text"><strong>Facebook</strong><small>MRR Painting Services</small></span>{ARROW}</a></li>
'''
else:
    fb_item = '''    <!-- Facebook: the page does not exist yet. Set FACEBOOK in build_pages.py and rebuild to show it here. -->
'''

card_desc = 'Contact card for MRR Painting Services. Call, text, email, follow us on Instagram and Facebook or save our contact in one tap.'
card = f'''{head('MRR Painting Services | Contact Card', card_desc, '/redirect', 'noindex, follow')}
<body class="cardpage">
{GTM_BODY}

{SPRITE}

<main class="bcard" id="main">
  <img class="watermark" src="/assets/logo/mrr-badge-white.svg" alt="" aria-hidden="true" width="760" height="563">
  <div class="bcard__head">
    <img src="/assets/logo/mrr-badge-white.svg" alt="" width="116" height="86">
    <h1 class="sr-only">MRR Painting Services</h1>
  </div>
  <ul class="bcard__links">
    <li><a href="/"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-globe"/></svg></span><span class="bcard__text"><strong>Website</strong><small>{HOST}</small></span>{ARROW}</a></li>
    <li><a href="tel:{PHONE_T}"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-phone"/></svg></span><span class="bcard__text"><strong>Call</strong><small>{PHONE}</small></span>{ARROW}</a></li>
    <li><a href="sms:{PHONE_T}"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-text"/></svg></span><span class="bcard__text"><strong>Text</strong><small>{PHONE}</small></span>{ARROW}</a></li>
    <li><a href="mailto:{EMAIL}"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-mail"/></svg></span><span class="bcard__text"><strong>Email</strong><small>{EMAIL.replace('@', '<wbr>@')}</small></span>{ARROW}</a></li>
    <li><a href="{INSTA}" target="_blank" rel="noopener"><span class="bcard__icon"><svg aria-hidden="true"><use href="#i-insta"/></svg></span><span class="bcard__text"><strong>Instagram</strong><small>@mrrpainting</small></span>{ARROW}</a></li>
{fb_item}  </ul>
  <a class="btn btn--light btn--block" href="/assets/mrr-painting-services.vcf" download><span class="btn__label">Save Our Contact</span><span class="btn__arrow"><svg aria-hidden="true"><use href="#i-contact"/></svg></span></a>
  <p class="bcard__foot mono"><span class="nw">South Yarmouth, MA</span> <span aria-hidden="true">·</span> <span class="nw">Mon to Sat, 7 AM to 5 PM</span></p>
</main>

{SCRIPTS}
</body>
</html>
'''
pages['redirect.html'] = card

for name, html in pages.items():
    with open(os.path.join(SITE, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    print('wrote', name, len(html))

vcf = '\r\n'.join([
    'BEGIN:VCARD', 'VERSION:3.0', 'N:;;;;', 'FN:MRR Painting Services', 'ORG:MRR Painting Services',
    'TITLE:House Painting on Cape Cod', f'TEL;TYPE=CELL,VOICE:{PHONE_T}', f'EMAIL;TYPE=INTERNET,WORK:{EMAIL}',
    f'URL:{D}/', 'ADR;TYPE=WORK:;;;South Yarmouth;MA;02664;USA',
    f'X-SOCIALPROFILE;TYPE=instagram:{INSTA}',
    f'X-SOCIALPROFILE;TYPE=facebook:{FACEBOOK}',
    'NOTE:Interior and exterior painting across Cape Cod. Mon to Sat\\, 7 AM to 5 PM.',
    'END:VCARD', ''])
with open(os.path.join(SITE, 'assets', 'mrr-painting-services.vcf'), 'w', encoding='utf-8', newline='') as f:
    f.write(vcf)
print('wrote vcf')
