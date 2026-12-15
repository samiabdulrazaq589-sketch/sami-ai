import os
from google import genai
from google.genai import types
import streamlit as st

st.set_page_config(page_title="سامي AI", page_icon="😎")
st.title("😎 شات سامي")
st.caption("ذكاء اصطناعي من تطوير سامي.. اسأل وأبشر بالسعد!")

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

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "هلا والله ومسهلا! أنا سامي، وش عندك من علوم أو أسئلة اليوم؟ 😎",
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("اكتب رسالتك لسامي هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("سامي قاعد يفكر..."):
            history = "\n".join(
                [f"{m['role']}: {m['content']}" for m in st.session_state.messages]
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.5,
                    tools=[types.Tool(google_search=types.GoogleSearch())],
                ),
            )
            st.markdown(response.text)
            st.session_state.messages.append(
                {"role": "assistant", "content": response.text}
            )
