# 🎙️ VocalTranscriptEpsi

Une application de transcription automatique de messages vocaux, propulsée par **Azure Speech Services**.

---

## 📌 Description

**VocalTranscriptEpsi** permet de transcrire automatiquement un fichier audio en texte grâce à l'intelligence artificielle d'Azure. L'utilisateur fournit un fichier audio (format `.wav` ou `.mp3`) et l'application retourne le texte correspondant.

## ❓ Problème résolu

Dans de nombreux contextes (réunions, cours, entretiens), il est fastidieux de retranscrire manuellement des enregistrements audio. **VocalTranscriptEpsi** automatise cette tâche en quelques secondes grâce à la reconnaissance vocale Azure.

---

## 👥 Membres du groupe

- Nicolas C.
- Edouard D.
- Thomas C.

---

## 🛠️ Technologies utilisées

- **Python**
- **Azure Cognitive Services – Speech SDK**

---

## ⚙️ Installation

### 1. Cloner le dépôt

```bash
git clone git@github.com:nicochnz/api_ia_epsi.git
cd api_ia_epsi
```

### 2. Créer un environnement virtuel (recommandé)

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

Le fichier `requirements.txt` contient notamment :

```
azure-cognitiveservices-speech
python-dotenv
```

---

## 🔐 Variables d'environnement

Créez un fichier **`.env`** à la racine du projet (ne jamais le committer sur GitHub) :

```env
AZURE_SPEECH_KEY=votre_clé_azure_ici
AZURE_SPEECH_REGION=votre_région_ici
```

> ⚠️ Le fichier `.env` est listé dans le `.gitignore` pour ne pas exposer vos clés publiquement.

---

## 🚀 Utilisation

```bash
python main.py --audio chemin/vers/fichier.wav
```

---

## 📁 Structure du projet

```
VocalTranscriptEpsi/
├── main.py               # Point d'entrée de l'application
├── transcriber.py        # Logique d'appel à l'API Azure Speech
├── requirements.txt      # Dépendances Python
├── .env.example          # Exemple de variables d'environnement
├── .gitignore
└── README.md
```

---

## 📄 Licence

Projet réalisé dans le cadre d'un atelier pédagogique à l'EPSI.