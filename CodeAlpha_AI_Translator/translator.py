import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="CodeAlpha AI Translator", page_icon="🌐")
st.title("🌐 AI Language Translator")

# Sidebar for language selection
languages = GoogleTranslator().get_supported_languages()
source_lang = st.selectbox("Select Source Language", ["auto"] + languages)
target_lang = st.selectbox("Select Target Language", languages, index=1)

# Text Input
text_to_translate = st.text_area("Enter text to translate:", placeholder="Type here...")

if st.button("Translate"):
    if text_to_translate:
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text_to_translate)
        st.success("### Translated Text:")
        st.write(translated)
    else:
        st.warning("Please enter some text.")