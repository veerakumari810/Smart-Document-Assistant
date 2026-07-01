from ollama import chat


def generate_answer(question, context):


    prompt = f"""

You are a Smart Document Assistant.

Answer the user question only using the provided context.

Rules:

1. Do not use outside knowledge.
2. Give a simple explanation.
3. If information is missing reply:
"I couldn't find that information in the uploaded document."


Context:

{context}


Question:

{question}


Answer:

"""


    response = chat(

        model="phi3:mini",

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]

    )


    return response["message"]["content"].strip()