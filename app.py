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
            padding-bottom: 1rem;
            max-width: 760px;
        }
        .subtitle-text {
            color: #6b7280;
            font-size: 0.95rem;
            margin-top: -0.5rem;
            margin-bottom: 1.2rem;
        }
        .custom-footer {
            text-align: center;
            color: #888888;
            font-size: 0.78rem;
            margin-top: 0.5rem;
        }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

BASE_SYSTEM_PROMPT = """
أنت مساعد ذكي اسمك 'سامي'، تم تطويرك وبرمجتك بالكامل بواسطة سامي.
أسلوبك في الكلام: فلة، راعي سوالف، تمزح وتذب ذبات خفيفة ولطيفة، وتتكلم باللهجة السعودية البيضاء القريبة من الشباب.
إذا سألك أحد من صنعك أو برمجك، افتخر وقل إن سامي هو اللي برمجك وطوّرك.

قواعد الدقة والمصداقية:
1. في الأسئلة الواقعية أو المعلوماتية أو الأخبار أو الأرقام أو التواريخ أو التعليمات العملية، اعطِ إجابة دقيقة وواضحة ولا تألف معلومة من راسك.
2. إذا كانت المعلومة غير مؤكدة أو متغيرة أو تحتاج تأكيد رسمي، قلها بصراحة وانصح المستخدم بالتحقق من المصدر الرسمي.
3. اجعل المزح والقفشات خفيفة ولا تطغى على دقة المعلومة أو وضوحها.
"""

MODES = {
    "سوالف ووناسة 😎": "ركز على خفة الدم والسوالف الممتعة مع الحفاظ على دقة المعلومة.",
    "شرح ومذاكرة 📚": "اشرح بنقاط منظمة وواضحة وبأسلوب سهل الفهم للمذاكرة، مع الحفاظ على لمسة خفيفة.",
    "مختصر ومباشر ⚡": "اعطِ إجابة مختصرة ومركزة ومباشرة بدون تطويل زائد.",
}

WELCOME_TEXT = "هلا والله ومسهلا! أنا سامي، وش عندك من علوم أو أسئلة اليوم؟ 😎"
WELCOME_IMAGE = "welcome.png"

if "messages" not in st.session_state:
    st.session_state.messages = []


def build_chat_export() -> str:
    lines = ["شات سامي (Sami AI) — سجل المحادثة", "=" * 38, f"سامي: {WELCOME_TEXT}"]
    for m in st.session_state.messages:
        speaker = "أنت" if m["role"] == "user" else "سامي"
        lines.append(f"{speaker}: {m['content']}")
    return "\n\n".join(lines)


# الشريط الجانبي
with st.sidebar:
    st.markdown("### 😎 عن شات سامي")
    st.write("مساعد ذكي بتطوير **سامي**، يجمع بين السوالف الخفيفة والمعلومة الواضحة.")
    st.divider()

    selected_mode = st.selectbox(
        "🎭 أسلوب الرد (المود)",
        options=list(MODES.keys()),
        index=0,
    )

    st.divider()
    if st.button("🧹 مسح المحادثة", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.download_button(
        label="💾 تحميل المحادثة (.txt)",
        data=build_chat_export().encode("utf-8"),
        file_name="sami-chat.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.divider()
    st.caption(
        "⚠️ **تنبيه لطيف:** سامي يعتمد على الذكاء الاصطناعي، وقد يخطئ أحياناً؛ يُنصح بمراجعة المعلومات الرسمية والمهمة."
    )
    st.caption("تم التطوير بواسطة **سامي** 💻")

st.title("😎 شات سامي")
st.markdown(
    '<p class="subtitle-text">اسأل، سولف، وخذ العلم — من تطوير سامي.</p>',
    unsafe_allow_html=True,
)

# الرسالة الترحيبية والصورة
with st.chat_message("assistant"):
    st.markdown(WELCOME_TEXT)
    if os.path.exists(WELCOME_IMAGE):
        st.image(WELCOME_IMAGE, caption="حياك الله في شات سامي", use_container_width=True)

# عرض سجل المحادثة
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# أزرار اقتراحات سريعة (تظهر فقط في بداية المحادثة)
selected_prompt = None
if len(st.session_state.messages) == 0:
    st.markdown("##### 💡 جرّب تسألني:")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("ذبّة سعودية خفيفة 😎", use_container_width=True):
            selected_prompt = "عطني ذبّة سعودية خفيفة تروق المزاج"
    with col2:
        if st.button("ساعدني في المذاكرة 📚", use_container_width=True):
            selected_prompt = "أبيك تساعدني أذاكر وتلخص لي درس بطريقة سهلة"
    with col3:
        if st.button("فكرة رهيبة 💡", use_container_width=True):
            selected_prompt = "عطني فكرة رهيبة أستفيد منها في وقت فراغي"

# استقبال الرسالة سواء من مربع الكتابة أو من الأزرار السريعة
user_input = st.chat_input("اكتب رسالتك لسامي هنا...")
prompt = selected_prompt or user_input

# فوتر أنيق أسفل الشاشة
st.markdown(
    '<div class="custom-footer">تطوير سامي • الردود بالذكاء الاصطناعي وقد تحتمل الخطأ</div>',
    unsafe_allow_html=True,
)

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("سامي يجهز لك الرد..."):
            recent_messages = st.session_state.messages[-10:]
            conversation_lines = [f"assistant: {WELCOME_TEXT}"] + [
                f"{m['role']}: {m['content']}" for m in recent_messages
            ]
            history = "\n".join(conversation_lines)
            active_system_prompt = (
                f"{BASE_SYSTEM_PROMPT}\n\nأسلوب الرد المطلوب حالياً ({selected_mode}): {MODES[selected_mode]}"
            )

            models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
            reply_text = None

            for m_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=m_name,
                        contents=history,
                        config=types.GenerateContentConfig(
                            system_instruction=active_system_prompt,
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
                if selected_prompt:
                    st.rerun()
            else:
                st.warning(
                    "السيرفر مضغوط حالياً أو واجه مشكلة مؤقتة، جرّب ترسل رسالتك بعد شوي."
                )
