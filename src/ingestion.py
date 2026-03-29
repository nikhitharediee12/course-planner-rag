import os

def load_documents(folder_path):
    documents = []
    
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            with open(os.path.join(folder_path, filename), "r", encoding="utf-8") as f:
                text = f.read()
                
                text = text.replace("\r", "\n").strip()
                
                print(f"{filename} length: {len(text)}")  # DEBUG
                
                documents.append({
                    "text": text,
                    "source": filename
                })
    
    return documents