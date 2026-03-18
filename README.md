# PDF Chatbot - Document Q&A System

A Python-based chatbot application that extracts text from PDF documents and answers questions based on their content using OpenAI's language models and embeddings.

## Features

- **PDF Text Extraction**: Automatically extracts text from PDF documents
- **Semantic Search**: Uses embeddings to find relevant content
- **Question Answering**: Generates intelligent answers based on document content
- **Multiple Documents**: Load and search across multiple PDFs
- **Simple CLI Interface**: Easy-to-use command-line interface
- **Metadata Extraction**: Retrieves document metadata when available

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (get one at https://platform.openai.com/api-keys)

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd c:\Source\Chatbot
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your OpenAI API key**:
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env  # Windows
     cp .env.example .env    # macOS/Linux
     ```
   - Edit `.env` and add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

## Usage

### Start the chatbot:
   ```bash
   python main.py
   ```

### Available Commands:

- **load `<path>`** - Load a PDF document
  ```
  > load my_document.pdf
  ```

- **ask `<question>`** - Ask a question about the loaded document
  ```
  > ask What is the main topic of this document?
  ```

- **list** - View all loaded documents
  ```
  > list
  ```

- **clear** - Remove all loaded documents
  ```
  > clear
  ```

- **help** - Display help information
  ```
  > help
  ```

- **exit** - Exit the chatbot
  ```
  > exit
  ```

## Example Workflow

```
> load research_paper.pdf
✓ Successfully loaded 'research_paper'
  Document contains 45678 characters

> ask What are the main findings?
Searching for answer...

Answer:
The research paper presents several key findings...

> ask Who conducted this research?
Searching for answer...

Answer:
The research was conducted by...

> list
Loaded documents (1):
  1. research_paper (45678 characters)

> exit
Goodbye!
```

## Configuration

Edit the `.env` file to customize:

- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `MODEL_NAME` - LLM model to use (default: gpt-3.5-turbo)
- `TEMPERATURE` - Response creativity level 0-1 (default: 0.7)

## Project Structure

```
.
├── main.py              # Main application entry point
├── pdf_processor.py     # PDF extraction and processing
├── qa_engine.py         # Question answering engine
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## How It Works

1. **PDF Processing**: PDFs are loaded and text is extracted page by page
2. **Text Chunking**: Large documents are split into smaller chunks for processing
3. **Embedding Creation**: Text is converted to vector embeddings using OpenAI's embedding model
4. **Similarity Search**: Questions are converted to embeddings and matched against document embeddings
5. **Answer Generation**: Relevant text chunks are sent to the LLM with the question to generate answers

## Troubleshooting

### Issue: "OPENAI_API_KEY not found"
**Solution**: Make sure you've created a `.env` file with your OpenAI API key. See Configuration section above.

### Issue: "No text found in PDF"
**Solution**: The PDF might be image-based (scanned). This tool works best with text-based PDFs.

### Issue: "ModuleNotFoundError"
**Solution**: Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: Slow responses
**Solution**: This is normal for the first request with a document, as embeddings need to be created. Subsequent queries will be faster.

## Limitations

- Works best with text-based PDFs (not scanned images)
- Response quality depends on OpenAI API limits and document clarity
- Large documents may take longer to process
- Requires active internet connection for OpenAI API calls

## Dependencies

- **PyPDF2**: PDF text extraction
- **LangChain**: LLM framework for question answering
- **OpenAI**: API access to GPT models and embeddings
- **Chroma**: Vector database for embeddings
- **python-dotenv**: Environment variable management

## License

This project is provided as-is for educational and personal use.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify your OpenAI API key is valid
3. Review PDF document format requirements
