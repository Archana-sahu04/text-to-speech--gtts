import streamlit as st
from gtts import gTTS
import os

st.title("Text to speech App using Streamlit and gTTS")

text=st.text_area('Enter your text here:')

language=st.selectbox("select language",["en","hi","bn","ta","te"])

if st.button("Generate speech"):
    if text.strip()!="":
        tts=gTTS(text=text,lang=language,slow=False)
        filename='speech.mp3'
        tts.save(filename)
        
        audio_file=open(filename,"rb")
        audio_bytes=audio_file.read()
        st. audio(audio_bytes,format="audio/mp3")
        
        st.success("Speech Generate Successfully!")
    else:
        st.waring("Please enter some text before converting.")