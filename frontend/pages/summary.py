import streamlit as st
import requests

st.markdown("""
<div class="page-header">
<h1>📊 Document Summary</h1>
<p>Generate AI Summary from uploaded document</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="summary-card">
📄 Click the button below to generate the document summary.
</div>
""", unsafe_allow_html=True)

if st.button("✨ Generate Summary", use_container_width=True):

    with st.spinner("Generating Summary..."):

        response = requests.post(
            "http://127.0.0.1:8000/summary"
        )

    if response.status_code == 200:

        data = response.json()

        st.markdown(f"""
        <div class="ai-message">
        🤖 {data["summary"]}
        </div>
        """, unsafe_allow_html=True)

    else:

        st.error("Please upload a document first.")