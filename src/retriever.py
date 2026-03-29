# 🔇 Suppress all warnings and logs
import warnings
import logging
import os
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"

warnings.filterwarnings("ignore")
logging.getLogger("langchain").setLevel(logging.ERROR)

# 🔇 HuggingFace + Transformers silence
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
os.environ["DISABLE_TQDM"] = "1"

# 🔇 Transformers logging
from transformers.utils import logging as hf_logging
hf_logging.set_verbosity_error()

# ✅ Imports
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


def load_retriever():
    # Load embeddings (clean + stable)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    # Load FAISS index
    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    # Create retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    return retriever


# 🔍 Test block (optional)
if __name__ == "__main__":
    retriever = load_retriever()

    query = "What are prerequisites for database management?"

    docs = retriever.invoke(query)

    print("\n🔎 Query:", query)
    print("=" * 50)

    for i, d in enumerate(docs, 1):
        print(f"\n📄 Result {i}")
        print(f"Source: {d.metadata.get('source', 'Unknown')}")
        print("-" * 40)
        print(d.page_content[:300])