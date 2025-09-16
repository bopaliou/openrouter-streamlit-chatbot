# 🤖 OpenRouter Streamlit Chatbot

Ce projet propose un chatbot interactif basé sur l’API [OpenRouter](https://openrouter.ai/) et développé avec [Streamlit](https://streamlit.io/). Il permet de discuter avec une intelligence artificielle directement depuis une interface web élégante.

## Fonctionnalités

- Interface utilisateur moderne et responsive
- Conversation en langage naturel avec l’IA
- Historique des messages affiché dans la barre latérale
- Réinitialisation rapide de la conversation

## Prérequis

- Python 3.8 ou supérieur
- Un compte et une clé API OpenRouter
- [uv](https://github.com/astral-sh/uv) comme gestionnaire de packages (optionnel mais recommandé pour des installations plus rapides)

## Installation

1. **Clone le dépôt :**
   ```bash
   git clone <url-du-repo>
   cd openrouter-streamlit-chatbot
   ```

2. **Crée un environnement virtuel et active-le :**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Installe les dépendances avec uv :**
   ```bash
   uv pip install -r requirements.txt
   ```
   > Si tu n’as pas uv, installe-le d’abord :
   > ```bash
   > pip install uv
   > ```

4. **Configure la clé API :**
   - Crée un fichier `.env` à la racine du projet (ou modifie-le) :
     ```
     OPENROUTER_API_KEY=sk-or-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
     ```

## Lancement

Démarre l’application Streamlit :
```bash
streamlit run chatbot.py
```

Accède ensuite à l’interface via [http://localhost:8501](http://localhost:8501).

## Structure du projet

- `chatbot.py` : Script principal Streamlit pour l’interface et la logique du chatbot
- `.env` : Stocke la clé API OpenRouter (ne pas partager ce fichier)
- `requirements.txt` : Liste des dépendances Python


## Personnalisation

Tu peux modifier le modèle IA ou les paramètres dans `chatbot.py` :
```python
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[...],
    ...
)
```
Consulte la [documentation OpenRouter](https://openrouter.ai/docs) pour explorer d’autres modèles ou options.

## Dépannage

- **Erreur 401 / User not found** : Vérifie que ta clé API est correcte et bien renseignée dans `.env`.
- **Problème d’installation** : Assure-toi d’utiliser uv ou pip dans un environnement virtuel propre.
- **Streamlit ne démarre pas** : Vérifie que toutes les dépendances sont installées et que tu utilises la bonne version de Python.

## Licence

Ce projet est proposé à des fins éducatives.  
N’hésite pas à l’adapter selon tes besoins !

---

*Développé avec ❤️, Python et Streamlit.*