import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# --- CONFIG ---
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    st.error("Il manque la clé API. Veuillez définir OPENROUTER_API_KEY dans le fichier .env.")
    st.stop()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)

st.set_page_config(page_title="Chatbot IA avec OpenRouter", page_icon="🤖", layout="centered")

# --- SIDEBAR ---
with st.sidebar:
    st.title("⚙️ Paramètres")
    st.markdown("Bienvenue dans ton **chatbot IA** connecté à OpenRouter.")
    if st.button("🔄 Réinitialiser la conversation"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Bonjour — je suis ton chatbot. Pose une question !"},
        ]
        st.rerun()
    # Historique de conversation
    st.markdown("---")
    st.subheader("📝 Historique")
    for i, msg in enumerate(st.session_state.get("messages", []), 1):
        role = "👤" if msg["role"] == "user" else "🤖"
        st.markdown(f"**{i}. {role}** {msg['content'][:100]}{'...' if len(msg['content'])>100 else ''}")

# --- TITRE ---
st.markdown("<h1 style='text-align: center;'>🤖 Chatbot IA élégant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Basé sur OpenRouter et Streamlit</p>", unsafe_allow_html=True)

# --- INIT SESSION ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Bonjour — je suis ton chatbot. Pose une question !"},
    ]

# --- AFFICHAGE MESSAGES ---
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.chat_message("user"):
            st.markdown(f"🧑‍💻 **Vous :**\n\n{message['content'].replace('<br>', '\n')}")
    else:
        with st.chat_message("assistant"):
            st.markdown(f"🤖 **IA :**\n\n{message['content'].replace('<br>', '\n')}")

# --- INPUT UTILISATEUR ---
user_input = st.chat_input("💬 Pose une question...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.spinner("⏳ L'IA réfléchit..."):
        messages = [{"role": msg["role"], "content": msg["content"]} for msg in st.session_state.messages]
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                max_tokens=800,
                temperature=0.2,
            )
            assistant_text = response.choices[0].message.content.replace("<br>", "\n")
        except Exception as e:
            assistant_text = f"⚠️ Erreur lors de l'appel à l'API : {e}"

    st.session_state.messages.append({"role": "assistant", "content": assistant_text})
    st.rerun()
