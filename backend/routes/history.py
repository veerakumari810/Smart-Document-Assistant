import streamlit as st

st.set_page_config(
    page_title="Chat History",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<div class="page-header">
<h1>📚 Chat History</h1>
<p>Your Previous Conversations</p>
</div>
""", unsafe_allow_html=True)

# Create history if not available
if "history" not in st.session_state:
    st.session_state.history = []

# Show history
if len(st.session_state.history) == 0:

    st.info("No chat history available.")

else:

    for chat in reversed(st.session_state.history):

        st.markdown(f"""
        <div class="user-message">
        👤 <b>Question:</b><br>
        {chat['question']}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="ai-message">
        🤖 <b>Answer:</b><br>
        {chat['answer']}
        </div>
        """, unsafe_allow_html=True)

        st.write("---")

# Clear history button
if st.button("🗑️ Clear History", use_container_width=True):

    st.session_state.history = []

    st.success("History Cleared Successfully")