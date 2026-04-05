🌐 My CodeAlpha Internship: AI Language Translator
Hey there! This is my first project for the CodeAlpha AI Internship. The goal was to build a functional, user-friendly translation tool that handles multiple languages on the fly.

I decided to use Streamlit for the frontend because it’s fast and keeps the focus on the logic rather than wrestling with HTML/CSS. For the "brain" of the app, I integrated the deep-translator library, which taps into the Google Translate API to handle over 100 languages.

🚀 What it actually does
No-guess Translation: I set it to "auto-detect" by default so you don't have to know the source language.

Clean Interface: No cluttered buttons—just an input box, a language picker, and your result.

Real-time Processing: It fetches the translation from the API almost instantly.

🛠️ The Tech Behind It
Python 3.13: (I had to fix some PATH issues on my Lenovo laptop to get this running!)

Deep-Translator: Chosen for its reliability compared to older libraries.

Streamlit: For the web-based UI.

📥 Running it on your machine
If you want to try this out locally, follow these steps:

Clone the folder:
git clone https://github.com/[Your-GitHub-Username]/CodeAlpha_AI_Translator.git

Get the libraries:
I've included a requirements.txt file to make this easy. Just run:
pip install -r requirements.txt

Fire it up:
streamlit run translator.py