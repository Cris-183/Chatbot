"""
QA Engine Module
Handles question answering using LangChain, embeddings, and LLMs.
"""

import os
from typing import List, Optional
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class QAEngine:
    """Question Answering engine using LangChain and OpenAI embeddings."""
    
    def __init__(self, model_name: str = "gpt-3.5-turbo", temperature: float = 0.7):
        """
        Initialize the QA Engine.
        
        Args:
            model_name: Name of the LLM model to use
            temperature: Temperature for LLM responses (0-1)
        """
        self.model_name = model_name
        self.temperature = temperature
        self.llm = None
        self.vector_store = None
        self.qa_chain = None
        self.documents = []
        
        # Initialize LLM
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the LLM instance."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Warning: OPENAI_API_KEY not found.\n"
                  "Please set the OPENAI_API_KEY environment variable.\n"
                  "You can create a .env file with: OPENAI_API_KEY=your_key_here")
            # Use a placeholder LLM for demonstration
            self.llm = None
        else:
            self.llm = OpenAI(
                model_name=self.model_name,
                temperature=self.temperature,
                openai_api_key=api_key
            )
    
    def add_document(self, text: str, doc_name: str = "document"):
        """
        Add a document to the knowledge base.
        
        Args:
            text: Text content of the document
            doc_name: Name identifier for the document
        """
        try:
            # Split text into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=["\n\n", "\n", " ", ""]
            )
            chunks = text_splitter.split_text(text)
            
            # Store document info
            self.documents.append({
                "name": doc_name,
                "chunks": len(chunks),
                "text": text
            })
            
            # Create or update vector store
            self._update_vector_store()
            
        except Exception as e:
            raise Exception(f"Error adding document: {str(e)}")
    
    def _update_vector_store(self):
        """Update the vector store with all documents."""
        try:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable not set")
            
            # Combine all documents
            all_text = "\n\n".join([doc["text"] for doc in self.documents])
            
            # Split into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=["\n\n", "\n", " ", ""]
            )
            chunks = text_splitter.split_text(all_text)
            
            # Create embeddings and vector store
            embeddings = OpenAIEmbeddings(openai_api_key=api_key)
            self.vector_store = Chroma.from_texts(
                texts=chunks,
                embedding=embeddings,
                collection_name="pdf_documents"
            )
            
            # Create QA chain
            if self.llm:
                self.qa_chain = RetrievalQA.from_chain_type(
                    llm=self.llm,
                    chain_type="stuff",
                    retriever=self.vector_store.as_retriever(search_kwargs={"k": 3})
                )
        
        except Exception as e:
            raise Exception(f"Error updating vector store: {str(e)}")
    
    def answer_question(self, question: str) -> str:
        """
        Answer a question based on the loaded documents.
        
        Args:
            question: The question to answer
            
        Returns:
            The answer based on the documents
        """
        if not self.documents:
            return "No documents loaded. Please load a PDF first."
        
        if not self.llm:
            return self._simple_search(question)
        
        try:
            if not self.qa_chain:
                self._update_vector_store()
            
            result = self.qa_chain.run(question)
            return result
        
        except Exception as e:
            return f"Error answering question: {str(e)}\n\n" \
                   "Make sure OPENAI_API_KEY is set in your .env file."
    
    def _simple_search(self, question: str) -> str:
        """
        Simple search-based answer when LLM is not available.
        Returns relevant text chunks without LLM interpretation.
        
        Args:
            question: The question to search for
            
        Returns:
            Relevant text from documents
        """
        try:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                return "Please set OPENAI_API_KEY environment variable to enable question answering."
            
            # Use vector store for semantic search
            embeddings = OpenAIEmbeddings(openai_api_key=api_key)
            
            all_text = "\n\n".join([doc["text"] for doc in self.documents])
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            chunks = text_splitter.split_text(all_text)
            
            vector_store = Chroma.from_texts(
                texts=chunks,
                embedding=embeddings
            )
            
            # Search for relevant chunks
            results = vector_store.similarity_search(question, k=3)
            
            if results:
                response = "Based on the documents, here's relevant information:\n\n"
                for i, result in enumerate(results, 1):
                    response += f"[Result {i}]\n{result.page_content}\n\n"
                return response
            else:
                return "No relevant information found in the documents."
        
        except Exception as e:
            return f"Error performing search: {str(e)}"
    
    def clear_documents(self):
        """Clear all loaded documents and vector store."""
        self.documents = []
        self.vector_store = None
        self.qa_chain = None
    
    def get_document_info(self) -> List[dict]:
        """Get information about loaded documents."""
        return self.documents
