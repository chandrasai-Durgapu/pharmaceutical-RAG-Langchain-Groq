
from langchain_groq import ChatGroq

from langchain_core.runnables import RunnablePassthrough
from server.database.chroma_db import db
from server.process_documents import process_documents
from server.prompt_template import prompt_template,output_parser
import os
from .config import GROQ_API_KEY


# Helper function to format retrieved documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def run_query(query):
    retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=GROQ_API_KEY,   # always comes from .env via config.py
        temperature=1
    )

    rag_chain = {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    } | prompt_template | llm | output_parser

    result = rag_chain.invoke(query)
    return result

# Example usage
import glob

project_root = os.getcwd()
data_folder = os.path.join(project_root, "data")
pdf_paths = glob.glob(os.path.join(data_folder, "*.pdf"))
print("Found PDFs:", pdf_paths)

if __name__ == "__main__":
    process_documents(pdf_paths)

    user_query = "What are the AI applications in drug discovery?"
    answer = run_query(user_query)
    print("Answer:", answer)
