import streamlit as st
import requests


st.markdown("""
<div class="page-header">
<h1>💬 AI Document Chat</h1>
<p>Ask anything from your uploaded documents</p>
</div>
""", unsafe_allow_html=True)



# Chat History

if "history" not in st.session_state:
    st.session_state.history = []



question = st.text_input(
    "Ask a question",
    placeholder="Ask your question here...",
    label_visibility="collapsed"
)



if st.button(
    "🚀 Ask AI",
    use_container_width=True
):

    if question:


        with st.spinner("Thinking..."):


            response = requests.post(

                "http://127.0.0.1:8000/query",

                json={
                    "question": question
                }

            )


            data = response.json()



        if "answer" in data:


            # Save Chat History

            st.session_state.history.append(

                {
                    "question": question,
                    "answer": data["answer"]
                }

            )



            # User Message

            st.markdown(

                f"""
                <div class="user-message">

                👤 {question}

                </div>
                """,

                unsafe_allow_html=True

            )



            # AI Answer

            st.markdown(

                f"""
                <div class="ai-message">

                🤖 {data["answer"]}

                </div>
                """,

                unsafe_allow_html=True

            )



            # Sources

            if "sources" in data:


                st.markdown(
                    "### 📚 Sources"
                )


                for i, source in enumerate(
                    data["sources"],
                    1
                ):


                    with st.expander(
                        f"📄 Source Chunk {i}"
                    ):

                        st.write(source)



        else:

            st.error(data)



# Previous Chat History

if st.session_state.history:


    st.divider()

    st.markdown(
        "### 🕘 Previous Questions"
    )


    for item in reversed(
        st.session_state.history
    ):


        st.markdown(

            f"""
            <div class="history-card">

            💬 {item["question"]}

            </div>
            """,

            unsafe_allow_html=True

        )