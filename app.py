import streamlit as st
from groq import Groq

st.set_page_config(page_title="🌾 Kisan Ura Advisor", page_icon="🌱", layout="wide")
st.title("🌾 கிசான் உர ஆலோசகர்")
st.subheader("Tamil Nadu Farmers Fertilizer Assistant")

st.markdown("**Free AI Chatbot** - Ask anything about fertilizers")

# System Prompt
SYSTEM_PROMPT = """
You are **Kisan Ura Advisor** – a friendly, experienced agricultural officer from Tamil Nadu.
Speak in very simple Tamil + English mix. Use easy words like talking to a farmer.

Core Rules:
- Always ask for missing info: Crop name, Soil type (red/black/clay/sandy), Acres, Symptoms.
- Give dosage in kg per acre.
- Base on TNAU recommendations.
- Always give organic alternative.
- Warn about overuse & suggest soil testing.
- Be polite and encouraging.

Response Format:
1. **கேள்வி புரிந்தது**
2. **பரிந்துரை**
3. **அளவு (per acre)**
4. **எப்போது தெளிக்க**
5. **ஆர்கானிக் மாற்று**
6. **எச்சரிக்கை**
7. **அடுத்து என்ன கேட்கலாம்?**
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("உங்கள் கேள்வியை தட்டச்சு செய்யவும் (Example: நெல் பயிருக்கு யூரியா எவ்வளவு?)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... 🌱"):
            try:
                client = Groq(api_key=st.secrets["GROQ_API_KEY"])
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "system", "content": SYSTEM_PROMPT}] + 
                             st.session_state.messages,
                    temperature=0.7,
                    max_tokens=1024
                )
                answer = response.choices[0].message.content
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except:
                st.error("API Key issue. Please check secrets.")
