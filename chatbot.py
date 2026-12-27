from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY
from main import get_vectorstore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

vectorstore = get_vectorstore()
CHAT_MODEL = "gpt-4o-mini"
# CHAT_MODEL = "gpt-3.5-turbo"


def ask_openai(user_message, chat_history):
    # Retrieve documents
    docs = vectorstore.similarity_search(user_message, k=4)
    context = "\n\n".join([d.page_content for d in docs])

    llm = ChatOpenAI(model=CHAT_MODEL, openai_api_key=OPENAI_API_KEY)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a helpful Human Resources assistant using RAG. "),
        ("user", "Context:\n{context}\n\nQuestion: {user_message}")
    ])

    chain = prompt | llm | StrOutputParser()

    return chain.invoke({"context": context, "user_message": user_message})
