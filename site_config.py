"""Shared business data, tracking IDs and content flags for every page generator.
Change a value here, then run: python build_pages.py && python build_lp.py
(index.html is hand written: keep its phone, email, GTM ID and ?v= in step with this file.)"""

# Final domain. Copies served from *.escolats.com.br (test environment) get noindex from the .htaccess.
SITE_URL = 'https://mrrpainting.com'
# Set True only when the site runs on the final domain: adds canonical tags to the landing page.
PRODUCTION = True

# Cache busting for CSS and JS. Change on every deploy.
V = '20261218.1'

# Google Tag Manager container (confirmed by the media manager). GA4 and Ads tags live inside GTM.
GTM_ID = 'GTM-MBSLQ7XJ'

# Business data
PHONE = '(774) 746-0720'
PHONE_T = '+17747460720'
EMAIL = 'mrrpaintingservices@gmail.com'
BASE_CITY = 'South Yarmouth, MA'
INSTA = 'https://www.instagram.com/mrrpainting/'
GOOGLE = 'https://share.google/KifPkr7HjXNF8S2WV'
FACEBOOK = 'https://www.facebook.com/profile.php?id=61591563478592'

# Content flags: anything False stays off the landing page until the client confirms it.
FLAGS = {
    'licensed_insured': False,   # show "Licensed & Insured" only after the documents are checked
    'free_estimate': False,      # switch every CTA to "Free" only if the client approves it
    'show_localities': False,    # publish the town list only after the client confirms it
}

# Launch towns from the brief. Shown only when FLAGS['show_localities'] is True.
LOCALITIES = ['South Yarmouth', 'West Yarmouth', 'Yarmouth Port', 'South Dennis', 'Dennis Port', 'Hyannis']

# Verified Google reviews, copied word for word with the author as published. Empty = section hidden.
# Example: {'text': '...', 'author': 'First L.', 'rating': 5, 'source': 'Google'}
REVIEWS = []

GTM_HEAD = f'''<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM_ID}');</script>
<!-- End Google Tag Manager -->'''

GTM_BODY = f'''<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->'''

# Web3Forms access key for the /lp/ forms (public by design, it only sends email to the
# address set in the Web3Forms dashboard). The CRM webhook is NOT here: it lives in
# api/config.local.php on the server, because this repository is public.
WEB3FORMS_LP = '68719d45-1376-461f-aa7f-162e8da29904'
