import chromadb
from chromadb.utils import embedding_functions
import uuid

# Use a persistent client if you want data to survive restarts, 
# but for this demo, Ephemeral is fine or directory-based.
# We'll use a local directory to be "Production-Ready-ish".
try:
    client = chromadb.PersistentClient(path="./chroma_db")
except:
    client = chromadb.Client() # Fallback

# Use OpenAI embeddings if key is present, else generic default (SentenceTransformer)
# For "Error Free" without forcing user to have OpenAI key immediately, we can use default (all-MiniLM-L6-v2) 
# which downloads locally. It's safer for a "run anywhere" demo.
openai_ef = embedding_functions.DefaultEmbeddingFunction()

collection = client.get_or_create_collection(name="research_docs", embedding_function=openai_ef)

class RAGService:
    @staticmethod
    def add_documents(documents, source):
        """
        documents: List of text chunks.
        source: URL or Filename.
        """
        ids = [str(uuid.uuid4()) for _ in documents]
        metadatas = [{"source": source} for _ in documents]
        
        collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        return len(ids)

    @staticmethod
    def query(query_text, n_results=3):
        results = collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        
        # Parse results into a clean list of dicts
        parsed_results = []
        if results['documents']:
            for i in range(len(results['documents'][0])):
                doc = results['documents'][0][i]
                meta = results['metadatas'][0][i]
                dist = results['distances'][0][i] if results['distances'] else 0
                # Convert distance to similarity score (approx 1 - dist for L2, but Chroma returns distance)
                # Let's just return the raw stats for display
                parsed_results.append({
                    "text": doc,
                    "source": meta['source'],
                    "score": round(1 - dist, 2) # Rough similarity
                })
        
        return parsed_results
