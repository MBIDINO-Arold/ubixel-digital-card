# UBIXEL Digital Business Card

Générateur Python de QR codes individuels et mini-site de cartes de visite numériques.

## 1. Pré-requis

- Python 3.9 ou plus récent
- Un compte GitHub
- Une connexion Internet pour publier le site et pour ouvrir les cartes depuis le QR code

## 2. Installation locale

Dans le dossier du projet :

```bash
python -m venv .venv
```

Windows :
```bash
.venv\Scripts\activate
```

macOS / Linux :
```bash
source .venv/bin/activate
```

Installer la dépendance :
```bash
pip install -r requirements.txt
```

## 3. Personnaliser la configuration

Ouvrir `config.json` et remplacer :
- `VOTRE-UTILISATEUR` par votre identifiant GitHub ;
- les URL des réseaux sociaux par les véritables pages UBIXEL.

Exemple d'adresse GitHub Pages :
`https://moncompte.github.io/ubixel-digital-card`

Placer le logo officiel UBIXEL dans `assets/logo.png` (PNG recommandé, fond transparent si possible).

## 4. Publier gratuitement avec GitHub Pages

1. Créer un dépôt GitHub nommé `ubixel-digital-card`.
2. Envoyer à la racine du dépôt les fichiers `index.html`, `style.css`, `app.js`, `config.json`, le dossier `assets/` et le dossier `data/`.
3. Dans GitHub : Settings > Pages.
4. Choisir le déploiement depuis la branche `main`, dossier `/ (root)`.
5. Enregistrer et attendre la publication.
6. Copier l'adresse GitHub Pages obtenue dans `base_url` du fichier `config.json`.
7. Mettre à jour `config.json` dans le dépôt.

Le site est statique : aucun serveur Python n'est nécessaire en production. GitHub Pages héberge gratuitement les fichiers statiques. L'accès aux fiches nécessite Internet.

## 5. Générer une carte

Depuis le dossier du projet :

```bash
python generate_card.py
```

Répondre aux questions. Le programme crée :
- `data/identifiant.json` : données du collaborateur ;
- `qrcodes/identifiant.png` : QR code couleur `#6365FF`.

Le QR code encode l'adresse de la fiche. Pour que le QR fonctionne, la fiche JSON doit être publiée sur GitHub Pages.

Après génération, envoyer sur GitHub le nouveau fichier JSON créé dans `data/`. Le QR code peut ensuite être imprimé sur la carte de visite.

## 6. Modifier une fiche existante

Modifier le fichier correspondant dans `data/`, puis republier le fichier sur GitHub. Le QR code reste identique tant que l'identifiant (slug) ne change pas.

## 7. À savoir

- L'enregistrement du contact télécharge un fichier `.vcf`, que le téléphone peut ouvrir pour proposer l'ajout au carnet d'adresses.
- Les liens téléphone et SMS ouvrent les applications compatibles du téléphone.
- WhatsApp, le site et les réseaux sociaux nécessitent Internet.
- Les icônes sociales sont des caractères stylisés pour éviter de charger une bibliothèque externe. Les liens sont configurés dans `config.json`.
- Les boutons d'action sont personnalisables dans `index.html`, `style.css` et `app.js`.
