#!/usr/bin/env python3
"""Assemble le site FFC Building à partir de template.html.
Usage : python3 build.py [config.json] [dossier_sortie]"""
import json, sys, re, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..')
SITE = cfg.get('site', 'https://ffcbuilding.github.io/')
TEL = cfg.get('tel', '')            # ex. 06 61 23 45 67
EMAIL = cfg.get('email', '')
digits = re.sub(r'\D', '', TEL)
TEL_INTL = ('212' + digits[1:]) if digits.startswith('0') else digits

def ic(d, extra=''):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{d}</svg>'

I = {
 'PHONE': ic('<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>'),
 'MAIL': ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
 'PIN': ic('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
 'DOC': ic('<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h7M9 17h5"/>'),
 'TEAM': ic('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 1.7 6 5"/>'),
 'CHART': ic('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
 'WALL': ic('<rect x="3" y="4" width="18" height="16"/><path d="M3 9.3h18M3 14.7h18M9 4v5.3M15 4v5.3M6 9.3v5.4M12 9.3v5.4M18 9.3v5.4M9 14.7V20M15 14.7V20"/>'),
 'HOUSE': ic('<path d="M3 11 12 3l9 8"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>'),
 'KEY': ic('<rect x="4" y="3" width="10" height="18"/><path d="M7 7h1M10 7h1M7 11h1M10 11h1M7 15h1M10 15h1"/><circle cx="18" cy="14" r="2.5"/><path d="M18 16.5V21M18 19h2"/>'),
 'ROLLER': ic('<rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h2v6h-8v3"/><rect x="10.5" y="15" width="3" height="6" rx="1"/>'),
 'TILE': ic('<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 12h18M12 3v18"/><path d="M3 21 21 3" stroke-opacity=".0"/>'),
 'BANK': ic('<path d="M3 9 12 4l9 5M4 21h16M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18"/>'),
 'LIST': ic('<path d="M9 6h12M9 12h12M9 18h12"/><path d="m3 6 1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17"/>'),
 'EYE': ic('<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
 'SHIELD': ic('<path d="M12 3 4 6v6c0 5 3.4 8.3 8 9 4.6-.7 8-4 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>'),
 'HELMET': ic('<path d="M3 17h18M4 17a8 8 0 0 1 16 0"/><path d="M10 9.3V6h4v3.3"/><path d="M3 17v2h18v-2"/>'),
}
WA_PATH = '<path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.3 1.4 3.6c.2.2 2.4 3.7 5.8 5.1 2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5 0-.2-.3-.3-.6-.4z"/>'
I['WA'] = f'<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor">{WA_PATH}</svg>'

logo = json.load(open('/tmp/claude-0/s/317516382924/logo/final.json' if False else os.path.join(HERE, 'logo.json')))
dark = logo['dark'].replace('<svg ', '<svg class="lg" role="img" aria-label="FFC Building" ', 1)

t = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
todo = '<b class="todo">à compléter</b>'
rep = {
 'SITE': SITE,
 'LOGO_DARK': dark, 'LOGO_DARK_F': dark,
 'TEL_LINK': f'tel:+{TEL_INTL}' if TEL else '#contact',
 'TEL_HTML': f'<a href="tel:+{TEL_INTL}">{html.escape(TEL)}</a>' if TEL else todo,
 'EMAIL_HTML': f'<a href="mailto:{EMAIL}">{html.escape(EMAIL)}</a>' if EMAIL else todo,
 'TEL_FOOT': f'<a href="tel:+{TEL_INTL}">{html.escape(TEL)}</a>' if TEL else 'Téléphone à compléter',
 'EMAIL_FOOT': f'<a href="mailto:{EMAIL}">{html.escape(EMAIL)}</a>' if EMAIL else 'E-mail à compléter',
 'TEL_INTL': TEL_INTL, 'EMAIL': EMAIL,
 'WA_FLOAT': f'<a class="wa" href="https://wa.me/{TEL_INTL}" aria-label="Nous écrire sur WhatsApp" rel="noopener"><svg viewBox="0 0 32 32">{WA_PATH}</svg></a>' if TEL else '',
}
ld = {
 "@context": "https://schema.org", "@type": "GeneralContractor",
 "name": "FFC Building SARL", "url": SITE, "logo": SITE + "apple-touch-icon.png", "image": SITE + "og-image.png",
 "description": "Construction d'immeubles et de villas, gros œuvre, rénovation et promotion immobilière au Maroc.",
 "address": {"@type": "PostalAddress", "streetAddress": "27 Cité Safae 4, Rue Sala Al Jadida, Imm. 27 Appt 5", "addressLocality": "Salé", "addressCountry": "MA"},
 "areaServed": "Maroc", "taxID": "71749989",
 "identifier": [{"@type": "PropertyValue", "name": "ICE", "value": "003877032000014"}, {"@type": "PropertyValue", "name": "RC", "value": "42481"}],
}
if TEL: ld["telephone"] = "+" + TEL_INTL
if EMAIL: ld["email"] = EMAIL
rep['JSONLD'] = json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')
for k, v in I.items(): rep['I_' + k] = v
def sub(m):
    k = m.group(1)
    if k not in rep: raise SystemExit('clé inconnue : ' + k)
    return rep[k]
page = re.sub(r'\{\{([A-Z_]+)\}\}', sub, t)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
print('ok', len(page), 'octets', 'tel' if TEL else 'sans tel', 'email' if EMAIL else 'sans email')
import datetime
open(os.path.join(out, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
open(os.path.join(out, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n</urlset>\n')
nf = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page introuvable · FFC Building</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.svg">
<style>@font-face{{font-family:O;src:url(/fonts/oswald-700.woff2)}}@font-face{{font-family:S;src:url(/fonts/sg-500.woff2)}}body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#111;color:#f4f2ee;font-family:S,system-ui,sans-serif;text-align:center;padding:24px;box-sizing:border-box}}.lg{{width:240px;height:auto}}h1{{font-family:O;font-size:64px;margin:28px 0 8px;color:#F5B700}}p{{color:#cfcac0;font-size:18px}}a{{display:inline-block;margin-top:20px;background:#F5B700;color:#111;padding:14px 22px;border-radius:6px;font-weight:700;text-decoration:none}}</style></head>
<body><main>{dark}<h1>Page introuvable</h1><p>Cette page n’existe pas ou a été déplacée.</p><a href="/">Retour à l’accueil</a></main></body></html>'''
open(os.path.join(out, '404.html'), 'w', encoding='utf-8').write(nf)
open(os.path.join(out, '.nojekyll'), 'w').write('')
