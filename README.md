# 📥 Multimedia Web Scrapping – PyQt  
Application PyQt permettant d’extraire automatiquement les fichiers multimédias d’un site web (PDF, Images, Audios, Vidéos) avec interface graphique, console temps réel et possibilité d’annuler le téléchargement.

![Screenshot](assets/screenshots/screenshot.png)

---

## 🚀 Fonctionnalités

- 🕸️ **Scraping automatique** d’un site web :
  - PDF
  - Images
  - Audios
  - Vidéos  
- 🎯 **Exploration intelligente** du site (même domaine, liens internes uniquement)
- 📦 Téléchargement organisé par dossiers :
  - `/pdfs`
  - `/images`
  - `/audios`
  - `/videos`
- ⏹️ **Bouton Annuler** pour stopper immédiatement le scraping
- 🖥️ **Console temps réel** style terminal (fond noir, couleur verte)
- 🌐 Choix du dossier de destination
- 🧭 Interface moderne, simple et intuitive via PyQt5

---

## 📂 Structure du projet

```

.
├── app.py
├── assets
│   └── screenshots
│       └── screenshot.png
├── README.md
└── requirements.txt

````

---

## 🛠️ Installation

### 1️⃣ Cloner le projet

```bash
git clone git@github.com:aliou90/Multimedia-Web-Scrapping-PyQt.git
cd Multimedia-Web-Scrapping-PyQt
````

### 2️⃣ Créer un environnement virtuel

```bash
python3 -m venv venv
source venv/bin/activate       # Linux / macOS
venv\Scripts\activate          # Windows
```

### 3️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## ▶️ Exécution

```bash
python app.py
```

---

## 🧪 Fonctionnement

1. Entrer l’URL d’un site web
2. Choisir les types de fichiers à extraire
3. Choisir un répertoire de sortie
4. Cliquer sur **Démarrer**
5. Suivre le scraping en temps réel dans la console
6. Utiliser **Annuler** à tout moment

---

## 📸 Capture d’écran

Voici un aperçu de l'application :

![Screenshot](assets/screenshots/screenshot.png)

---

## 📘 Technologies utilisées

* **Python 3**
* **PyQt5** – Interface graphique
* **Requests** – Récupération des pages web
* **BeautifulSoup4** – Parsing HTML
* **Threading (QThread)** – Scraping sans bloquer l’interface

---

## 🤝 Contribution

Les PR sont les bienvenues.

---

## 📄 Licence

Ce projet est distribué sous licence **MIT**.

---

## 👤 Auteur

**Aliou Mbengue**
📧 [mbengue.tech@gmail.com](mailto:mbengue.tech@gmail.com)
💼 GitHub : [https://github.com/aliou90](https://github.com/aliou90)

