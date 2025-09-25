# Resume RAG Chatbot 🤖📄

A Retrieval Augmented Generation (RAG) chatbot built with Streamlit and LangChain that allows you to chat with your resume documents. The chatbot uses Ollama's Llama 3.1 model to provide intelligent responses based on your resume content.

## Features

- 📄 **Document Processing**: Automatically loads and processes markdown files from your resume folder
- 🔍 **Intelligent Search**: Uses vector embeddings to find relevant information
- 💬 **Conversational Memory**: Maintains context across the conversation
- 📚 **Source Citations**: Shows which documents were used to generate responses
- 🎨 **Modern UI**: Clean and intuitive Streamlit interface

## Prerequisites

### 1. Install Ollama

Download and install Ollama from [ollama.ai](https://ollama.ai/)

### 2. Install Llama 3.1 Model

```bash
# Pull the required model
ollama pull llama3.1:8b

# Start Ollama server (if not already running)
ollama serve
```

### 3. Python Requirements

- Python 3.8 or higher
- pip package manager

## Installation

1. **Clone or download this project**

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your resume documents**
   ```
   project_root/
   ├── app.py
   ├── requirements.txt
   ├── README.md
   └── resume/
       ├── experience/
       │   ├── job1.md
       │   └── job2.md
       ├── education/
       │   ├── degree1.md
       │   └── degree2.md
       ├── skills/
       │   └── technical_skills.md
       └── projects/
           ├── project1.md
           └── project2.md
   ```

## Document Structure

Create a `resume/` folder with subfolders for different sections of your resume. Each subfolder should contain `.md` (Markdown) files with your content.

### Example folder structure:
- `resume/experience/` - Work experience and job history
- `resume/education/` - Educational background
- `resume/skills/` - Technical and soft skills
- `resume/projects/` - Personal and professional projects
- `resume/certifications/` - Certifications and achievements

### Example document format:

**resume/experience/software_engineer.md**
```markdown
# Software Engineer - Tech Company

**Duration**: January 2022 - Present
**Location**: San Francisco, CA

## Responsibilities
- Developed and maintained web applications using React and Node.js
- Collaborated with cross-functional teams to deliver features
- Implemented automated testing and CI/CD pipelines

## Key Achievements
- Reduced application load time by 40%
- Led a team of 3 junior developers
- Successfully launched 5 major features
```

## Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the chatbot**
   Open your browser and go to `http://localhost:8501`

3. **Start chatting**
   - Ask questions about your resume: "What programming languages do I know?"
   - Query specific experiences: "Tell me about my work at Tech Company"
   - Get summaries: "Summarize my educational background"

## Example Questions

- "What are my key technical skills?"
- "Describe my work experience at [Company Name]"
- "What projects have I worked on?"
- "What is my educational background?"
- "What achievements should I highlight?"
- "How many years of experience do I have in [technology]?"

## Features Explained

### Document Processing
- Automatically loads all `.md` files from the resume folder
- Splits documents into chunks for efficient retrieval
- Creates vector embeddings using Ollama

### Conversational Memory
- Maintains context throughout the conversation
- Remembers previous questions and answers
- Allows for follow-up questions

### Source Citations
- Shows which documents were used to answer your question
- Displays relevant excerpts from your resume
- Helps verify the accuracy of responses

## Troubleshooting

### Common Issues

1. **"Ollama connection error"**
   - Make sure Ollama is installed and running: `ollama serve`
   - Verify the model is installed: `ollama list`

2. **"No documents found"**
   - Check that the `resume/` folder exists
   - Ensure you have `.md` files in the subfolders
   - Verify file permissions

3. **"Failed to create vector store"**
   - Delete the `vector_db/` folder if it exists
   - Restart the application
   - Check available disk space

4. **Slow responses**
   - Consider using a smaller model like `llama3.1:7b`
   - Reduce chunk size in the configuration
   - Ensure adequate system resources

### Performance Tips

- Use shorter documents for faster processing
- Organize documents logically in subfolders
- Restart the app if you add new documents
- Clear the vector database when making significant changes

## Customization

### Change the Model
Edit the `MODEL` variable in `app.py`:
```python
MODEL = "llama3.1:7b"  # or any other Ollama model
```

### Adjust Chunk Size
Modify text splitting parameters:
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # Increase for longer chunks
    chunk_overlap=100,  # Adjust overlap
)
```

### Modify Temperature
Adjust response creativity:
```python
llm = ChatOllama(
    model=MODEL,
    temperature=0.3,  # Lower = more focused, Higher = more creative
)
```

## File Structure

```
resume-rag-chatbot/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── vector_db/            # Auto-generated vector database (gitignored)
└── resume/               # Your resume documents
    ├── experience/
    ├── education/
    ├── skills/
    └── projects/
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your setup matches the requirements
3. Check Ollama documentation for model-specific issues
4. Create an issue with detailed error messages

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [LangChain](https://langchain.com/)
- Uses [Ollama](https://ollama.ai/) for local LLM inference
- Vector storage by [Chroma](https://www.trychroma.com/)