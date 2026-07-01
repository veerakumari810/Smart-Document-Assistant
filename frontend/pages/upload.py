import streamlit as st
import requests

st.title("📄 Smart Document Assistant")

st.subheader("📤 Upload Document")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    if st.button("Process Document"):

        response = requests.post(
            "http://127.0.0.1:8000/upload",
            files=files
        )

        data = response.json()

        if response.status_code == 200:

            st.success("Document Processed Successfully 🎉")
            st.json(data)

            st.session_state["uploaded"] = True

        else:

            st.error(data)

st.divider()

st.subheader("💬 Chat with Document")

if "uploaded" not in st.session_state:

    st.info("Please upload document first")

else:

    question = st.text_input(
        "Ask a question from your document"
    )

    if st.button("Ask"):

        response = requests.post(
            "http://127.0.0.1:8000/query",
            json={
                "question": question
            }
        )

        st.write("Status Code:", response.status_code)
        st.write("Response Text:", response.text)

        try:

            data = response.json()

            if "answer" in data:

                st.success("Answer")
                st.write(data["answer"])

            else:

                st.error(data)

        except Exception as e:

            st.error(f"JSON Error: {e}")
