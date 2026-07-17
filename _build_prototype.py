# -*- coding: utf-8 -*-
"""Câble les écrans Stitch exportés en un prototype HTML local cliquable.
- Réécrit les <a> (navbar, footer, CTA, fil d'Ariane) selon le texte du lien.
- Carte contextuelle : pages publiques vs pages admin.
- Injecte un menu flottant "Toutes les pages" sur chaque page (filet de sécurité).
"""
import os, re, html, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "_raw")

ADMIN_FILES = {
    "connexion-admin", "admin-tableau-de-bord", "admin-inscriptions",
    "admin-contenu", "admin-candidatures", "admin-parametres",
}

# --- Pages du prototype (pour le menu flottant), groupées ---
GROUPS = [
    ("Pages publiques", [
        ("accueil.html", "Accueil"),
        ("programme.html", "Programme"),
        ("intervenants.html", "Intervenants"),
        ("projets-concours.html", "Projets & Concours"),
        ("sponsoring.html", "Sponsoring & Partenariat"),
        ("archives.html", "Archives"),
        ("inscription.html", "Inscription"),
        ("contact.html", "Contact"),
    ]),
    ("Pages de détail", [
        ("detail-edition-2025.html", "Détail édition 2025"),
        ("fiche-intervenant.html", "Fiche intervenant"),
        ("article.html", "Article d'actualité"),
        ("fiche-partenaire.html", "Fiche partenaire"),
    ]),
    ("Espace compte", [
        ("confirmation-inscription.html", "Confirmation d'inscription"),
        ("connexion.html", "Connexion"),
        ("mot-de-passe-oublie.html", "Mot de passe oublié"),
        ("reinitialisation.html", "Réinitialisation"),
        ("creation-compte.html", "Création de compte"),
        ("mon-espace.html", "Mon espace"),
    ]),
    ("Back-office (admin)", [
        ("connexion-admin.html", "Connexion admin"),
        ("admin-tableau-de-bord.html", "Tableau de bord"),
        ("admin-inscriptions.html", "Gestion des inscriptions"),
        ("admin-contenu.html", "Gestion de contenu"),
        ("admin-candidatures.html", "Candidatures & jury"),
        ("admin-parametres.html", "Paramètres"),
    ]),
    ("Système", [
        ("mentions-legales.html", "Mentions légales"),
        ("p404.html", "Page 404"),
    ]),
]

# fichier de sortie = fichier source (accueil géré via index.html)
FILES = [f for (_title, pages) in GROUPS for (f, _label) in pages]

ICON_RE = re.compile(
    r"<svg\b.*?</svg>"
    r"|<span[^>]*material-(?:symbols|icons)[^>]*>.*?</span>"
    r"|<i\b[^>]*>.*?</i>",
    re.DOTALL | re.IGNORECASE,
)

def norm(s):
    s = ICON_RE.sub(" ", s)                  # retire icônes (ligatures Material, svg, <i>)
    s = html.unescape(s)
    s = re.sub(r"<[^>]+>", "", s)            # enlève les balises internes restantes
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "", s)
    return s

PUBLIC_MAP = {
    "accueil": "accueil.html", "lasemainedelindustrie": "accueil.html",
    "retouralaccueil": "accueil.html", "retourasaccueil": "accueil.html",
    "voirlesitepublic": "accueil.html", "plandusite": "accueil.html",
    "aproposdelesi": "accueil.html", "lecampusinphb": "accueil.html",
    "programme": "programme.html", "voirleprogramme": "programme.html",
    "leprogramme": "programme.html", "consulterleprogramme": "programme.html",
    "intervenants": "intervenants.html", "lesintervenants": "intervenants.html",
    "voirlesintervenants": "intervenants.html", "touslesintervenants": "intervenants.html",
    "decouvrezdautresintervenants": "intervenants.html",
    "projets": "projets-concours.html", "projetsconcours": "projets-concours.html",
    "projetsetconcours": "projets-concours.html", "concours": "projets-concours.html",
    "leconcours": "projets-concours.html", "participerauconcours": "projets-concours.html",
    "sponsoring": "sponsoring.html", "sponsoringpartenariat": "sponsoring.html",
    "sponsoringetpartenariat": "sponsoring.html", "partenariat": "sponsoring.html",
    "partenaires": "sponsoring.html", "devenirpartenaire": "sponsoring.html",
    "devenezpartenaire": "sponsoring.html", "devenirpartenaireouvotretour": "sponsoring.html",
    "archives": "archives.html", "voirlesarchives": "archives.html",
    "editionsprecedentes": "archives.html",
    "sinscrire": "inscription.html", "inscription": "inscription.html",
    "inscrivezvous": "inscription.html", "jeminscris": "inscription.html",
    "sinscriremaintenant": "inscription.html", "reserverstand": "inscription.html",
    "validermoninscription": "confirmation-inscription.html",
    "confirmation": "confirmation-inscription.html",
    "nouscontacter": "contact.html", "contact": "contact.html",
    "contacteznous": "contact.html", "informationspratiques": "contact.html",
    "faq": "contact.html", "questionsfrequentes": "contact.html",
    "consulterlafaqcomplete": "contact.html", "voirtouteslesquestions": "contact.html",
    "voiritineraire": "contact.html", "voiritinerairedetaille": "contact.html",
    "mentionslegales": "mentions-legales.html",
    "politiquedeconfidentialite": "mentions-legales.html", "confidentialite": "mentions-legales.html",
    "monespace": "mon-espace.html", "monbadge": "mon-espace.html",
    "connexion": "connexion.html", "seconnecteravotreespace": "connexion.html",
    "jaidejauncompte": "connexion.html",
    "seconnecter": "mon-espace.html",
    "creeruncompte": "creation-compte.html", "creeruncomptegratuit": "creation-compte.html",
    "creezuncompte": "creation-compte.html", "pasencoredecompte": "creation-compte.html",
    "creermoncompte": "mon-espace.html",
    "motdepasseoublie": "mot-de-passe-oublie.html",
    "envoyerlelien": "connexion.html", "envoyerlelienderecuperation": "connexion.html",
    "envoyerlesinstructions": "connexion.html",
    "reinitialiser": "connexion.html", "reinitialisermonmotdepasse": "connexion.html",
    "definirlenouveaumotdepasse": "connexion.html",
    "retouralaconnexion": "connexion.html", "retouralapageconnexion": "connexion.html",
    "voirleditionendetail": "detail-edition-2025.html", "voirledetail": "detail-edition-2025.html",
    "voirlaretrospective": "detail-edition-2025.html", "revivrelevenement": "detail-edition-2025.html",
    "lirelarticle": "article.html", "lirelasuite": "article.html", "enlirelus": "article.html",
    "voirleprofil": "fiche-intervenant.html", "voirlafiche": "fiche-intervenant.html",
    "rencontrezles": "fiche-partenaire.html", "voirlafichepartenaire": "fiche-partenaire.html",
    "espaceadministrateur": "connexion-admin.html", "administration": "connexion-admin.html",
    "accesadministrateur": "connexion-admin.html",
}

ADMIN_MAP = {
    "tableaudebord": "admin-tableau-de-bord.html",
    "lasemainedelindustrie": "admin-tableau-de-bord.html", "si2026": "admin-tableau-de-bord.html",
    "inscriptions": "admin-inscriptions.html", "gestiondesinscriptions": "admin-inscriptions.html",
    "programme": "admin-contenu.html", "gestionduprogramme": "admin-contenu.html",
    "intervenants": "admin-contenu.html", "gestiondesintervenants": "admin-contenu.html",
    "partenaires": "admin-contenu.html", "actualites": "admin-contenu.html",
    "archives": "admin-contenu.html",
    "concours": "admin-candidatures.html", "candidatures": "admin-candidatures.html",
    "gestiondescandidatures": "admin-candidatures.html",
    "parametres": "admin-parametres.html",
    "voirlesitepublic": "accueil.html",
    "deconnexion": "connexion-admin.html", "sedeconnecter": "connexion-admin.html",
    "accederaubackoffice": "admin-tableau-de-bord.html",
    "accederalespacedadmin": "admin-tableau-de-bord.html",
    "connexion": "connexion-admin.html", "seconnecter": "admin-tableau-de-bord.html",
    "motdepasseoublie": "mot-de-passe-oublie.html",
}

A_RE = re.compile(r"<a\b([^>]*)>(.*?)</a>", re.DOTALL | re.IGNORECASE)
HREF_RE = re.compile(r'\shref\s*=\s*"(.*?)"', re.IGNORECASE | re.DOTALL)

def rewrite_links(htmltext, mapping):
    count = [0]
    def repl(m):
        attrs, inner = m.group(1), m.group(2)
        key = norm(inner)
        target = mapping.get(key)
        if not target:
            return m.group(0)
        if HREF_RE.search(attrs):
            new_attrs = HREF_RE.sub(' href="%s"' % target, attrs, count=1)
        else:
            new_attrs = attrs + ' href="%s"' % target
        count[0] += 1
        return "<a%s>%s</a>" % (new_attrs, inner)
    out = A_RE.sub(repl, htmltext)
    return out, count[0]

# --- Menu flottant "Toutes les pages" ---
def build_menu(current):
    items = []
    for title, pages in GROUPS:
        items.append('<div class="pv-grp">%s</div>' % html.escape(title))
        for f, label in pages:
            cur = ' pv-cur' if f == current else ''
            items.append('<a class="pv-lnk%s" href="%s">%s</a>' % (cur, f, html.escape(label)))
    links = "\n".join(items)
    return """
<!-- === PROTOTYPE NAV (injecté) === -->
<style>
#pv-fab{position:fixed;right:18px;bottom:18px;z-index:99999;background:#0F172A;color:#fff;
border:1px solid #05549D;border-radius:9999px;padding:10px 16px;font:600 13px/1 'Inter',system-ui,sans-serif;
cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.35);display:flex;align-items:center;gap:8px}
#pv-fab .pv-dot{width:7px;height:7px;border-radius:9999px;background:#F0A504;display:inline-block}
#pv-panel{position:fixed;right:18px;bottom:64px;z-index:99999;width:288px;max-height:72vh;overflow:auto;
background:#0F172A;color:#e5e7eb;border:1px solid #1e293b;border-radius:12px;padding:14px 14px 18px;
box-shadow:0 16px 40px rgba(0,0,0,.5);display:none;font-family:'Inter',system-ui,sans-serif}
#pv-panel.pv-open{display:block}
#pv-panel .pv-hd{font:700 12px/1.3 'Space Grotesk','Inter',monospace;letter-spacing:.12em;text-transform:uppercase;color:#F0A504;margin:0 0 4px}
#pv-panel .pv-sub{font-size:11px;color:#94a3b8;margin:0 0 12px}
#pv-panel .pv-grp{font:700 10px/1 monospace;letter-spacing:.14em;text-transform:uppercase;color:#64748b;margin:14px 0 6px;border-top:1px solid #1e293b;padding-top:12px}
#pv-panel .pv-grp:first-of-type{border-top:0;padding-top:0}
#pv-panel .pv-lnk{display:block;padding:7px 10px;border-radius:8px;color:#e5e7eb;text-decoration:none;font-size:13px;transition:background .12s}
#pv-panel .pv-lnk:hover{background:#1e293b;color:#fff}
#pv-panel .pv-cur{background:#05549D;color:#fff;font-weight:600}
@media print{#pv-fab,#pv-panel{display:none!important}}
</style>
<button id="pv-fab" onclick="var p=document.getElementById('pv-panel');p.classList.toggle('pv-open')">
<span class="pv-dot"></span>Toutes les pages</button>
<div id="pv-panel">
<p class="pv-hd">Prototype — SI 2026</p>
<p class="pv-sub">Naviguez entre les %d écrans. Les liens de la navbar, du footer et les CTA sont câblés.</p>
%s
</div>
<script>
(function(){
 function nrm(s){return (s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();}
 var FLOW={
  "se connecter":"mon-espace.html","connexion a mon espace":"mon-espace.html",
  "creer mon compte":"mon-espace.html","valider mon inscription":"confirmation-inscription.html",
  "finaliser mon inscription":"confirmation-inscription.html",
  "acceder au back office":"admin-tableau-de-bord.html","se connecter au back office":"admin-tableau-de-bord.html",
  "envoyer le lien":"connexion.html","envoyer les instructions":"connexion.html",
  "envoyer le lien de recuperation":"connexion.html",
  "reinitialiser mon mot de passe":"connexion.html","reinitialiser le mot de passe":"connexion.html",
  "definir le nouveau mot de passe":"connexion.html"
 };
 document.addEventListener('click',function(e){
  var el=e.target.closest('button, a[href="#"], a:not([href])');
  if(!el||el.id==='pv-fab'||el.closest('#pv-panel'))return;
  var c=el.cloneNode(true);
  c.querySelectorAll('.material-symbols-outlined,.material-icons,svg,i').forEach(function(n){n.remove();});
  var t=nrm(c.textContent);
  if(!t)return;
  for(var k in FLOW){ if(t===k||t.indexOf(k)!==-1){ e.preventDefault(); location.href=FLOW[k]; return; } }
 },true);
})();
</script>
<!-- === /PROTOTYPE NAV === -->
""" % (len(FILES), links)

def process(fname):
    stem = fname[:-5] if fname.endswith(".html") else fname
    src = os.path.join(RAW, stem + ".html")
    with open(src, "r", encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    mapping = ADMIN_MAP if stem in ADMIN_FILES else PUBLIC_MAP
    text, n = rewrite_links(text, mapping)
    menu = build_menu(stem + ".html")
    if "</body>" in text:
        text = text.replace("</body>", menu + "\n</body>", 1)
    else:
        text += menu
    out = os.path.join(BASE, stem + ".html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    return n

total = 0
for f in FILES:
    n = process(f)
    total += n
    print("%-28s %3d liens câblés" % (f, n))

# index.html -> redirige vers accueil.html
with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as fh:
    fh.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
             '<meta http-equiv="refresh" content="0; url=accueil.html">'
             '<title>La Semaine de l\'Industrie 2026 — Prototype</title></head>'
             '<body>Redirection vers <a href="accueil.html">l\'accueil</a>…</body></html>')

print("\nTOTAL: %d liens câblés sur %d pages (+ index.html)" % (total, len(FILES)))
