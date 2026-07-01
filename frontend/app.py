import streamlit as st


st.set_page_config(
    page_title="Smart Document Assistant",
    page_icon="📄",
    layout="wide"
)


# ---------------- CSS ----------------

st.markdown("""
<style>

body{
    background:#f8fafc;
}


.main-title{
    font-size:42px;
    font-weight:800;
    color:#0f172a;
}


.sub-title{
    font-size:18px;
    color:#64748b;
}


.card{

    background:white;
    padding:25px;
    border-radius:18px;
    box-shadow:0px 5px 20px rgba(0,0,0,0.08);
    height:150px;

}


.card-title{

font-size:22px;
font-weight:700;
color:#2563eb;

}


.card-text{

font-size:15px;
color:#475569;

}



.workflow{

background:#eff6ff;
padding:20px;
border-radius:15px;

}



.tech{

background:#ffffff;
padding:18px;
border-radius:12px;
box-shadow:0px 3px 12px rgba(0,0,0,0.06);

}


</style>

""",unsafe_allow_html=True)



# ---------------- Sidebar ----------------


st.sidebar.image(
"https://cdn-icons-png.flaticon.com/512/2991/2991108.png",
width=80
)


st.sidebar.title(
"Smart Assistant"
)


st.sidebar.markdown(
"""
AI Document Intelligence Platform

Powered by RAG Architecture
"""
)


st.sidebar.divider()


st.sidebar.info(
"""
📤 Upload Documents

💬 Ask Questions

🔍 Semantic Search

🤖 AI Answers
"""
)



# ---------------- Header ----------------


st.markdown(
"""
<div class="main-title">

📄 Smart Document Assistant

</div>

<div class="sub-title">

AI Powered Document Question Answering System using Retrieval Augmented Generation

</div>

""",
unsafe_allow_html=True
)


st.write("")



# ---------------- Stats ----------------


c1,c2,c3,c4 = st.columns(4)


c1.metric(
"Documents",
"∞",
"Upload"
)


c2.metric(
"Embedding",
"384",
"Vector Size"
)


c3.metric(
"Vector DB",
"FAISS",
"Active"
)


c4.metric(
"Architecture",
"RAG",
"AI"



)



st.divider()



# ---------------- Cards ----------------


col1,col2,col3 = st.columns(3)



with col1:

    st.markdown(
    """
    <div class="card">

    <div class="card-title">
    📤 Document Upload
    </div>

    <br>

    Upload PDF files and convert them into searchable knowledge.

    </div>

    """,
    unsafe_allow_html=True
    )



with col2:

    st.markdown(
    """
    <div class="card">

    <div class="card-title">
    🔍 Smart Retrieval
    </div>

    <br>

    FAISS performs semantic similarity search.

    </div>

    """,
    unsafe_allow_html=True
    )



with col3:

    st.markdown(
    """
    <div class="card">

    <div class="card-title">
    🤖 AI Response
    </div>

    <br>

    Generate accurate answers from documents.

    </div>

    """,
    unsafe_allow_html=True
    )



st.write("")



# ---------------- Architecture ----------------


st.subheader(
"🏗️ RAG Architecture Flow"
)



st.markdown(
"""

<div class="workflow">

<center>

📄 PDF Upload

⬇️

📝 Text Extraction

⬇️

✂️ Text Chunking

⬇️

🔢 Embeddings Generation

⬇️

🗄️ FAISS Vector Database

⬇️

🔎 Retriever

⬇️

🤖 LLM Answer Generation

⬇️

💬 Final Response

</center>


</div>

""",
unsafe_allow_html=True
)



st.write("")



# ---------------- Technology ----------------


st.subheader(
"🚀 Technology Stack"
)


t1,t2,t3,t4 = st.columns(4)



with t1:

    st.markdown(
    """
    <div class="tech">

    🐍 Python

    <br><br>

    Backend Logic

    </div>
    """,
    unsafe_allow_html=True
    )


with t2:

    st.markdown(
    """
    <div class="tech">

    ⚡ FastAPI

    <br><br>

    API Layer

    </div>
    """,
    unsafe_allow_html=True
    )


with t3:

    st.markdown(
    """
    <div class="tech">

    🔥 FAISS

    <br><br>

    Vector Search

    </div>
    """,
    unsafe_allow_html=True
    )


with t4:

    st.markdown(
    """
    <div class="tech">

    🧠 LLM

    <br><br>

    Answer Generation

    </div>
    """,
    unsafe_allow_html=True
    )



st.divider()


st.caption(
"Smart Document Assistant | RAG Based AI Document Intelligence System"
)