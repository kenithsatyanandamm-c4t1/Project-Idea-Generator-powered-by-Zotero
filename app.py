import streamlit as st
from pyzotero import zotero
from google import genai

MASTER_GEMINI_KEY = st.secrets["GEMINI_KEY"]

st.set_page_config(page_title="Zotero AI Project Mentor", page_icon="")
st.title("Research-to-Project Generator")
st.write("Enter your Zotero details to get AI-powered engineering project ideas based on your papers.")

with st.sidebar:
    st.header("Your Zotero Library")
    u_id = st.text_input("Zotero User ID (Find it in Zotero Settings)")
    u_key = st.text_input("Zotero API Key", type="password")
    st.info("Your keys are used only for this session.")

if st.button("Generate Ideas"):
    if not u_id or not u_key:
        st.error("Please provide your Zotero ID and API Key in the sidebar!")
    else:
        with st.spinner("Reading your papers..."):
            try:
                zot = zotero.Zotero(u_id, 'user', u_key)
                items = zot.top(limit=5)
                
                context_text = ""
                for item in items:
                    title = item['data'].get('title', 'No Title')
                    abstract = item['data'].get('abstractNote', 'No Abstract')
                    context_text += f"Paper Title: {title}\nAbstract: {abstract}\n\n"

                client = genai.Client(api_key=MASTER_GEMINI_KEY)
                prompt = f"Suggest 3 engineering mini-projects based on these papers:\n{context_text}"

                response = client.models.generate_content(
                    model="gemini-2.5-flash", 
                    contents=prompt
                )

                st.success("Project Ideas for You:")
                st.markdown(response.text)
                st.balloons()

            except Exception as e:
                st.error(f"Error: {e}")
