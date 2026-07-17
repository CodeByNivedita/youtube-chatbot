from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class ChatBot:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-5-mini",
            temperature=0
        )

        self.prompt = ChatPromptTemplate.from_template(
            """
You are an AI YouTube assistant.

Answer ONLY using the provided transcript context.

If the answer is not present in the transcript, say:
"I couldn't find this information in the video."

Transcript Context:
{context}

Question:
{question}

Instructions:
- Be accurate.
- Keep the answer concise.
- Mention timestamps whenever relevant.
- Never make up information.
"""
        )

    def chat(self, question: str, documents):

        context = ""

        for doc in documents:

            start = doc.metadata["start"]
            end = doc.metadata["end"]

            context += f"""
Timestamp: {start:.2f}s - {end:.2f}s

{doc.page_content}

"""

        chain = self.prompt | self.llm

        response = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return response.content