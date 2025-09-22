
from langchain_groq import ChatGroq

from langchain_core.runnables import RunnablePassthrough
from server.database.chroma_db import db
from server.process_documents import process_documents
from server.prompt_template import prompt_template,output_parser
import os






# Helper function to format retrieved documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def run_query(query, groq_api_key):
    retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=groq_api_key,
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
    # Optional: Process some PDF files first
    
    # pdf_paths = [".data/AI_in_Drug_Discovery.pdf", ".data/Vaccine_Development_Workflow.pdf"]
    process_documents(pdf_paths)

    # Run a query
    groq_api_key = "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"
    user_query = "What are the AI applications in drug discovery?"
    answer = run_query(user_query, groq_api_key)
    print("Answer:", answer)

