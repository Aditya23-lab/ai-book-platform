from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Persistent client
chroma_client = chromadb.PersistentClient(path="./chroma_db")


# 🔥 ALWAYS GET FRESH COLLECTION
def get_collection():
    return chroma_client.get_or_create_collection(name="books")


# 🔹 Store embeddings
def store_books_embeddings(books):
    print("🔥 EMBEDDING FUNCTION CALLED")

    # 🔥 DELETE OLD COLLECTION COMPLETELY
    try:
        chroma_client.delete_collection(name="books")
    except:
        pass

    collection = chroma_client.get_or_create_collection(name="books")

    print("TOTAL BOOKS:", len(books))

    for book in books:
        print("STORING:", book.title)

        embedding = model.encode(book.description or "")

        collection.add(
            documents=[book.description or ""],
            embeddings=[embedding.tolist()],
            ids=[str(book.id)],
            metadatas=[{
                "title": book.title,
                "url": book.url
            }]
        )


# 🔹 Query embeddings
def query_books(question):
    collection = get_collection()

    print("🔥 QUERY FUNCTION CALLED")

    # 🔥 CHECK HOW MANY ITEMS EXIST
    all_data = collection.get()
    print("TOTAL STORED:", len(all_data.get("ids", [])))

    query_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=3
    )

    print("QUERY RESULTS:", results)

    return results