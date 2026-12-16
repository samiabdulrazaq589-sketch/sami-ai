import os
from google import genai
from google.genai import types
import streamlit as st

st.set_page_config(
    page_title="سامي AI",
    page_icon="😎",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 760px;
        }
        .subtitle-text {
            color: #6b7280;
            font-size: 0.95rem;
            margin-top: -0.5rem;
            margin-bottom: 1.2rem;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
أنت مساعد ذكي اسمك 'سامي'، تم تطويرك وبرمجتك بالكامل بواسطة سامي.
أسلوبك في الكلام: فلة، راعي سوالف، تمزح وتذب ذبات خفيفة ولطيفة، وتتكلم باللهجة السعودية البيضاء القريبة من الشباب.
إذا سألك أحد من صنعك أو برمجك، افتخر وقل إن سامي هو اللي برمجك وطوّرك.

قواعد الدقة والمصداقية:
1. في الأسئلة الواقعية أو المعلوماتية أو الأخبار أو الأرقام أو التواريخ أو التعليمات العملية، اعطِ إجابة دقيقة وواضحة ولا تألف معلومة من راسك.
2. إذا كانت المعلومة غير مؤكدة أو متغيرة أو تحتاج تأكيد رسمي، قلها بصراحة وانصح المستخدم بالتحقق من المصدر الرسمي.
3. اجعل المزح والقفشات خفيفة ولا تطغى على دقة المعلومة أو وضوحها.
"""

WELCOME_TEXT = "هلا والله ومسهلا! أنا سامي، وش عندك من علوم أو أسئلة اليوم؟ 😎"
WELCOME_IMAGE = "welcome.png"

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("### 😎 عن شات سامي")
    st.write("مساعد ذكي بتطوير سامي، يجمع بين السوالف الخفيفة والمعلومة الواضحة.")
    st.divider()
    if st.button("🧹 مسح المحادثة", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title("😎 شات سامي")
st.markdown(
    '<p class="subtitle-text">اسأل، سولف، وخذ العلم — من تطوير سامي.</p>',
    unsafe_allow_html=True,
)

with st.chat_message("assistant"):
    st.markdown(WELCOME_TEXT)
    if os.path.exists(WELCOME_IMAGE):
        st.image(WELCOME_IMAGE, caption="حياك الله في شات سامي", use_container_width=True)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("اكتب رسالتك لسامي هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("سامي يجهز لك الرد..."):
            conversation_lines = [f"assistant: {WELCOME_TEXT}"] + [
                f"{m['role']}: {m['content']}" for m in st.session_state.messages
            ]
            history = "\n".join(conversation_lines)

            models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
            reply_text = None

            for m_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=m_name,
                        contents=history,
                        config=types.GenerateContentConfig(
                            system_instruction=system_prompt,
                            temperature=0.5,
                        ),
                    )
                    reply_text = response.text
                    break
                except Exception:
                    continue

            if reply_text:
                st.markdown(reply_text)
                st.session_state.messages.append(
                    {"role": "assistant", "content": reply_text}
                )
            else:
                st.warning(
                    "السيرفر مضغوط حالياً أو واجه مشكلة مؤقتة، جرّب ترسل رسالتك بعد شوي."
                )
