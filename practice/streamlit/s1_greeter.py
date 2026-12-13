"""
🟢 EASY · Exercise S1: Greeter
Task: a name box + a language dropdown (English / Tamil / Hindi).
      The button shows a greeting in the chosen language.

1. TYPE the code from 03-PRACTICE.md, Exercise S1, below this box. Typing it (not pasting) is how you learn.
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s1_greeter.py
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Type the code from the guide here (start with: import streamlit as st).
import streamlit as st
st.title("Greeting App")
name=st.text_input("Enter your name")
language=st.selectbox(
      "Choose your language",["English","Tamil","Hindi"]
)
if st.button("Greet me:"):
      if language=="English":
            st.success("Hello "+name+"!")
      elif language=="Tamil":
            st.success("வணக்கம் "+name+"!")
      else:
            st.success("नमस्ते "+name+"!")
