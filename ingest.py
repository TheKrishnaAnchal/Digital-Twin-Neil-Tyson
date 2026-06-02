import os
import chromadb

def chunk_text_by_paragraphs(file_path):
    """Reads a text file and splits it into logical paragraph chunks."""
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    
    paragraphs = text.split("\n\n")
    chunks = []
    
    for para in paragraphs:
        para = para.strip()
        if para: 
            chunks.append(para)
    return chunks

def build_vector_database():
    print("🚀 Initializing local ChromaDB Vector Store...")
    chroma_client = chromadb.PersistentClient(path="./chroma_storage")
    
    # By not passing an embedding_function, Chroma automatically uses its robust 
    # local sentence-transformers model. This completely bypasses all API errors!
    collection = chroma_client.get_or_create_collection(name="tyson_cosmic_knowledge")
    
    data_folder = "./data"
    all_chunks = []
    all_metadata = []
    all_ids = []
    id_counter = 0
    
    if not os.path.exists(data_folder) or not os.listdir(data_folder):
        print("⚠️ 'data' folder is empty! Make sure 'tyson_content.txt' is inside it.")
        return

    print("🧠 Generating embeddings locally (Bypassing API limits)...")
    
    for filename in os.listdir(data_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(data_folder, filename)
            chunks = chunk_text_by_paragraphs(file_path)
            print(f"📖 Loaded {len(chunks)} paragraphs from {filename}")
            
            for chunk in chunks:
                all_chunks.append(chunk)
                all_metadata.append({"source": filename})
                all_ids.append(f"chunk_id_{id_counter}")
                id_counter += 1
                
    if all_chunks:
        print("💾 Saving texts and vectors to local database storage...")
        # We just pass the raw documents; Chroma handles the math locally
        collection.add(
            documents=all_chunks,
            metadatas=all_metadata,
            ids=all_ids
        )
        print("✅ Success! Your vector database is built and ready.")
    else:
        print("❌ Error: No text data found to process.")

if __name__ == "__main__":
    build_vector_database()