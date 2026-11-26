#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur de cartes QR UBIXEL.
Chaque carte crée un fichier JSON dans data/ et un QR PNG dans qrcodes/.
Le QR ouvre la page universelle hébergée sur GitHub Pages.
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

try:
    import qrcode
    from qrcode.constants import ERROR_CORRECT_H
except ImportError:
    print("Dépendance manquante. Installez-la avec : pip install -r requirements.txt")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
QR_DIR = ROOT / "qrcodes"
CONFIG_FILE = ROOT / "config.json"

def slugify(value):
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "collaborateur"

def ask(label, default=""):
    value = input(f"{label}" + (f" [{default}]" if default else "") + " : ").strip()
    return value or default

def main():
    print("\n=== UBIXEL | Générateur de carte de visite numérique ===\n")
    config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    name = ask("Nom et prénom")
    if not name:
        print("Le nom est obligatoire.")
        return
    title_fr = ask("Fonction en français")
    title_en = ask("Fonction en anglais")
    phone = ask("Téléphone au format international, ex. +2376XXXXXXXX")
    whatsapp = ask("WhatsApp au format international sans +, ex. 2376XXXXXXXX",
                   re.sub(r"\D", "", phone))
    email = ask("Adresse e-mail professionnelle")
    location = ask("Ville / pays", "Yaoundé, Cameroun")
    slug = ask("Identifiant de la carte (sans espaces)", slugify(name))
    slug = slugify(slug)

    profile = {
        "name": name,
        "title_fr": title_fr,
        "title_en": title_en,
        "phone": phone,
        "whatsapp": whatsapp,
        "email": email,
        "location": location,
        "company": config["company"],
        "tagline": config["tagline"],
        "website": config["website"],
        "logo": config.get("logo", "assets/logo.png"),
        "socials": config["socials"]
    }

    DATA_DIR.mkdir(exist_ok=True)
    QR_DIR.mkdir(exist_ok=True)
    (DATA_DIR / f"{slug}.json").write_text(
        json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Remplacez USERNAME par le nom de votre compte GitHub.
    page_url = config["base_url"].rstrip("/") + "/?card=" + quote(slug)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=12,
        border=4
    )
    qr.add_data(page_url)
    qr.make(fit=True)
    image = qr.make_image(fill_color="#6365FF", back_color="white").convert("RGB")
    qr_path = QR_DIR / f"{slug}.png"
    image.save(qr_path)

    print("\nCarte créée avec succès.")
    print(f"Fiche : data/{slug}.json")
    print(f"QR code : qrcodes/{slug}.png")
    print(f"Adresse encodée : {page_url}")
    print("\nIMPORTANT : publiez les fichiers du projet sur GitHub Pages avant de tester le QR.")
    print("Après chaque modification d'une fiche, republiez le fichier JSON correspondant.")

if __name__ == "__main__":
    main()
