"""
PDF Chatbot - Main Application
A chatbot that answers questions based on PDF document content.
"""

import os
import sys
from pathlib import Path
from pdf_processor import PDFProcessor
from qa_engine import QAEngine

def main():
    """Main function to run the PDF Chatbot."""
    
    # Initialize PDF processor and QA engine
    processor = PDFProcessor()
    qa_engine = QAEngine()
    
    print("=" * 60)
    print("PDF CHATBOT - Document Q&A System")
    print("=" * 60)
    print("\nCommands:")
    print("  load <path>        - Load a PDF document")
    print("  ask <question>     - Ask a question about the document")
    print("  list               - List loaded documents")
    print("  clear              - Clear all loaded documents")
    print("  help               - Show this help message")
    print("  exit               - Exit the chatbot")
    print("-" * 60)
    
    loaded_documents = {}
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
            
            # Parse command
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            argument = parts[1] if len(parts) > 1 else ""
            
            if command == "exit":
                print("Goodbye!")
                break
            
            elif command == "help":
                print("\nCommands:")
                print("  load <path>        - Load a PDF document")
                print("  ask <question>     - Ask a question about the document")
                print("  list               - List loaded documents")
                print("  clear              - Clear all loaded documents")
                print("  help               - Show this help message")
                print("  exit               - Exit the chatbot")
            
            elif command == "load":
                if not argument:
                    print("Error: Please provide a file path. Usage: load <path>")
                    continue
                
                try:
                    print(f"Loading PDF: {argument}...")
                    text = processor.extract_text_from_pdf(argument)
                    doc_name = Path(argument).stem
                    loaded_documents[doc_name] = text
                    qa_engine.add_document(text, doc_name)
                    print(f"✓ Successfully loaded '{doc_name}'")
                    print(f"  Document contains {len(text)} characters")
                except FileNotFoundError:
                    print(f"Error: File '{argument}' not found.")
                except Exception as e:
                    print(f"Error loading PDF: {str(e)}")
            
            elif command == "ask":
                if not argument:
                    print("Error: Please provide a question. Usage: ask <question>")
                    continue
                
                if not loaded_documents:
                    print("Error: No documents loaded. Please load a PDF first using 'load <path>'")
                    continue
                
                try:
                    print("\nSearching for answer...")
                    answer = qa_engine.answer_question(argument)
                    print(f"\nAnswer:\n{answer}")
                except Exception as e:
                    print(f"Error answering question: {str(e)}")
            
            elif command == "list":
                if loaded_documents:
                    print(f"\nLoaded documents ({len(loaded_documents)}):")
                    for i, doc_name in enumerate(loaded_documents.keys(), 1):
                        char_count = len(loaded_documents[doc_name])
                        print(f"  {i}. {doc_name} ({char_count} characters)")
                else:
                    print("No documents loaded yet.")
            
            elif command == "clear":
                loaded_documents.clear()
                qa_engine.clear_documents()
                print("✓ All documents cleared.")
            
            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
