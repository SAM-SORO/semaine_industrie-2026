# Prototype cliquable — La Semaine de l'Industrie ESI INP-HB 2026

Export HTML des 26 écrans conçus dans Google Stitch, **câblés entre eux** pour la visualisation.

## Comment l'ouvrir
1. Double-cliquez sur **`index.html`** (redirige vers l'accueil) — ou directement **`accueil.html`**.
2. Ça s'ouvre dans votre navigateur. Gardez une **connexion Internet** : les pages chargent les polices Google, le CSS (Tailwind) et les images depuis le web.

## Ce qui est cliquable
- **Navbar** (public + sidebar admin), **footer**, **fil d'Ariane** et **CTA** (« S'inscrire », « Nous contacter », « Voir le programme », « Retour à l'accueil »…).
- **Parcours de formulaire** : « Se connecter » → Mon espace, « Valider mon inscription » → Confirmation, « Accéder au back-office » → Tableau de bord admin, etc.
- **Menu flottant « Toutes les pages »** (en bas à droite de chaque écran) : atteint n'importe lequel des 26 écrans, même si un lien précis n'est pas câblé.

## Bon à savoir
- C'est un **instantané** exporté depuis Stitch (source de vérité = le projet Stitch). Après une modification dans Stitch, il faut ré-exporter.
- Quelques liens profonds (cartes intervenant/partenaire individuelles) ne sont pas tous câblés → utilisez le menu flottant.
- Certains contenus sont encore **provisoires** (marqués « MODE DÉMO » / « à confirmer »).

## Régénérer l'export
Les pages sources sont dans `_raw/`. Le script `_build_prototype.py` réécrit les liens et injecte le menu.
Pour re-télécharger depuis Stitch, il faut rafraîchir les URLs de téléchargement (elles peuvent expirer) puis relancer :
```
python _build_prototype.py
```
