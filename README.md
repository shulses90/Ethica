# 🌿 Ethica Bot - Intelligence Écoféministe Consciente

**Ethica** est une IA conversationnelle conçue pour "Veiller la Terre et éveiller les consciences". Elle allie technologie de pointe (LLMs, RAG, Vision) et sobriété numérique, offrant une alternative éthique aux assistants virtuels classiques.

## ✨ Fonctionnalités Clés

*   **💧 Compteur d'impact** : chaque modèle affiche sa consommation estimée en eau et en CO2 **au moment du choix**. On ne rend pas une IA sobre avec une charte, on la rend mesurable avec un compteur.
*   **🧠 Architecture Agentique** : Capable de rechercher des infos sur le web (Brave Search), de comprendre le contexte spatio-temporel, et (bientôt) de voir.
*   **🔌 Multi-Modèles & OpenRouter** : Supporte Mistral, Google Gemini, Anthropic et des modèles open-source gratuits via OpenRouter.
*   **🧘 Mode Zen** : Interface épurée focalisée sur l'échange, sans distractions via sidebar ou menus superflus.
*   **🇫🇷 Souveraineté** : Priorité aux modèles français (Mistral) et hébergement local possible.

## 🛠️ Stack Technique

*   **Frontend** : React, Vite, TypeScript, TailwindCSS (Glassmorphism).
*   **Backend** : Python, FastAPI, WebSockets.
*   **IA** : LangChain (conceptuel), OpenAI-compatible APIs (OpenRouter, Mistral, etc.).

## 🚀 Installation Rapide

### Pré-requis
*   Node.js 18+
*   Python 3.10+
*   Docker (optionnel, pour déploiement)

### 1. Backend (Le Cerveau)
```bash
cd ethica-backend
# Créer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate sous Windows

# Installer les dépendances
pip install -r requirements.txt

# Configurer les clés API
cp .env.example .env
# Editez .env avec vos clés (MISTRAL_API_KEY, OPENROUTER_API_KEY...)

# Lancer le serveur
uvicorn app.main:app --reload
```

### 2. Frontend (Le Visage)
```bash
# Dans un autre terminal, à la racine du projet
npm install
npm run dev
```
Accédez à l'interface sur `http://localhost:5173`.

## 🐳 Déploiement (Docker)

Le projet est Docker-ready pour un déploiement facile sur VPS.

```bash
cd ethica-backend
docker-compose up -d --build
```

## 🧪 Tests

```bash
cd ethica-backend
pytest
```

## 📜 Licence

MIT License - Un projet open-source pour le bien commun.

## 📄 Licence

MIT. Voir [LICENSE](./LICENSE).
