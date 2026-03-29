from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=["\n\n", "\n", ".", " ", ""]
    )
    
    chunks = []
    
    for doc in documents:
        split_texts = splitter.split_text(doc["text"])
        
        # DEBUG PRINT (temporary)
        print(f"{doc['source']} → {len(split_texts)} chunks")
        
        for chunk in split_texts:
            chunks.append({
                "text": chunk,
                "source": doc["source"]
            })
    
    return chunks