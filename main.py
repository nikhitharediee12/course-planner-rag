from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.vectorstore import create_vectorstore

def main():
    print("Loading documents...")
    docs = load_documents("data/raw")
    
    print(f"Loaded {len(docs)} documents")

    print("Chunking documents...")
    chunks = chunk_documents(docs)
    print(f"Created {len(chunks)} chunks")

    print("Creating vector store...")
    create_vectorstore(chunks)

    print("✅ Vector DB created successfully!")

if __name__ == "__main__":
    main()