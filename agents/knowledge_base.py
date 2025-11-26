"""Knowledge base management with vector database."""
import chromadb
from chromadb.config import Settings
from typing import List, Dict, Optional
from utils.parsers import parse_document, chunk_text
from utils.embeddings import EmbeddingModel
import uuid


class KnowledgeBase:
    """Manages document ingestion and retrieval using ChromaDB."""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        """Initialize knowledge base with ChromaDB."""
        self.client = chromadb.Client(Settings(
            persist_directory=persist_directory,
            anonymized_telemetry=False
        ))
        self.embedding_model = EmbeddingModel()
        self.collection = None
        self.documents = []
        self.html_content = None
        
    def create_collection(self, name: str = "qa_knowledge"):
        """Create or get collection."""
        try:
            self.collection = self.client.get_collection(name)
            self.client.delete_collection(name)
        except:
            pass
        
        self.collection = self.client.create_collection(
            name=name,
            metadata={"description": "QA Agent Knowledge Base"}
        )
    
    def ingest_document(self, content: str, filename: str):
        """Ingest a single document into the knowledge base."""
        parsed = parse_document(content, filename)
        self.documents.append(parsed)
        
        # Special handling for HTML
        if parsed['type'] == 'html':
            self.html_content = content
            return
        
        # Chunk the content
        chunks = chunk_text(parsed['content'], chunk_size=800, overlap=150)
        
        # Generate embeddings
        embeddings = self.embedding_model.embed_texts(chunks)
        
        # Prepare metadata
        ids = [str(uuid.uuid4()) for _ in chunks]
        metadatas = [
            {
                "source": filename,
                "type": parsed['type'],
                "chunk_index": i
            }
            for i in range(len(chunks))
        ]
        
        # Add to collection
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas
        )
    
    def ingest_documents(self, documents: List[Dict[str, str]]):
        """Ingest multiple documents."""
        self.create_collection()
        
        for doc in documents:
            self.ingest_document(doc['content'], doc['filename'])
    
    def query(self, query_text: str, n_results: int = 5) -> List[Dict]:
        """Query the knowledge base."""
        if not self.collection:
            return []
        
        # Generate query embedding
        query_embedding = self.embedding_model.embed_text(query_text)
        
        # Query collection
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and results['documents'][0]:
            for i, doc in enumerate(results['documents'][0]):
                formatted_results.append({
                    'content': doc,
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i] if 'distances' in results else None
                })
        
        return formatted_results
    
    def get_html_content(self) -> Optional[str]:
        """Get the stored HTML content."""
        return self.html_content
    
    def get_all_documents(self) -> List[Dict]:
        """Get all ingested documents."""
        return self.documents
    
    def clear(self):
        """Clear the knowledge base."""
        if self.collection:
            try:
                self.client.delete_collection(self.collection.name)
            except:
                pass
        self.collection = None
        self.documents = []
        self.html_content = None
