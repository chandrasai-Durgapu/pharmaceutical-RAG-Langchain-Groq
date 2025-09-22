from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
import os

# create a folder named "pharma_db" in the project root
project_dir = os.getcwd()   # current working directory (project root if you run from there)
folder_name = "pharma_db"
folder_path = os.path.join(project_dir, folder_name)

if not os.path.exists(folder_path):
    os.makedirs(folder_path)
    print(f"Created folder: {folder_path}")
else:
    print(f"Folder already exists: {folder_path}")


# Initialize Embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

db=Chroma(collection_name="pharma_database", embedding_function=embeddings,persist_directory="./pharma_db")

