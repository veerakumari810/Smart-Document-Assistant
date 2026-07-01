import streamlit as st

st.markdown("""
<div class="page-header">
<h1>📚 Chat History</h1>
<p>Your Previous Questions</p>
</div>
""", unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

if len(st.session_state.history) == 0:
    st.info("No chat history available.")
else:
    for chat in reversed(st.session_state.history):

        st.markdown(f"""
        <div class="user-message">
        👤 {chat['question']}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="ai-message">
        🤖 {chat['answer']}
        </div>
        """, unsafe_allow_html=True)

        st.write("---")

if st.button("🗑️ Clear History", use_container_width=True):
    st.session_state.history = []
    st.success("History Cleared Successfully")