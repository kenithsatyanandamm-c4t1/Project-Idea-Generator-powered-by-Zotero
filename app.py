import streamlit as st
from pyzotero import zotero
from google import genai

# --- 1. PAGE CONFIG & STYLING ---
st.set_page_config(page_title="AI Research Mentor", page_icon=" ")
st.title("AI Research Project Generator")
st.markdown("This tool pulls your latest research from **Zotero** and uses **Gemini AI** to suggest engineering projects.")

# --- 2. SIDEBAR FOR KEYS ---
with st.sidebar:
    st.header("API Configuration")
    z_id = st.text_input("Zotero User ID", value="******") # You can hardcode or type it here
    z_key = st.text_input("Zotero API Key", type="password")
    g_key = st.text_input("Gemini API Key", type="password")
    
    st.info("Your keys are used only for this session and are not stored.")

# --- 3. MAIN LOGIC ---
if st.button("Generate Project Ideas"):
    if not z_key or not g_key:
        st.warning("Please enter your API keys in the sidebar first!")
    else:
        with st.spinner("Fetching Zotero papers and consulting AI..."):
            try:
                # Get Zotero Data
                zot = zotero.Zotero(z_id, 'user', z_key)
                items = zot.top(limit=5)

                context_text = ""
                for item in items:
                    title = item['data'].get('title', 'No Title')
                    abstract = item['data'].get('abstractNote', 'No Abstract')
                    context_text += f"Paper Title: {title}\nAbstract: {abstract}\n\n"

                # Ask Gemini
                client = genai.Client(api_key=g_key)
                prompt = f"I am an engineering student. Based on these papers:\n{context_text}\nSuggest 3 mini-projects with a Name, 2-sentence description, and research relation."

                response = client.models.generate_content(
                    model="gemini-2.5-flash", 
                    contents=prompt
                )

                # --- 4. DISPLAY RESULTS ---
                st.success("Ideas Generated!")
                st.markdown("---")
                st.markdown(response.text)
                st.balloons ()  

            except Exception as e:
                st.error(f"An error occurred: {e}")