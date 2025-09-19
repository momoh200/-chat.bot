import streamlit as st
import wikipedia

st.set_page_config(page_title="بوت ذكاء اصطناعي بسيط", page_icon="🤖")

st.title("🤖 بوت ذكاء اصطناعي بسيط")
st.write("اكتب أي سؤال وسيتم جلب الإجابة من ويكيبيديا!")

# إدخال المستخدم
question = st.text_input("اكتب سؤالك هنا:")

if st.button("ابحث"):
    if question.strip() != "":
        try:
            summary = wikipedia.summary(question, sentences=2, auto_suggest=False)
            st.subheader("✅ الإجابة:")
            st.write(summary)
        except Exception as e:
            st.error("❌ لم أجد إجابة. حاول بكلمة مختلفة.")
    else:
        st.warning("⚠️ الرجاء كتابة سؤال أولاً.")
