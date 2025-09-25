import streamlit as st
from langchain.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
import glob
import shutil

# Load model and setup RAG chain
@st.cache_resource
def load_model():
    DB_NAME = "vector_db"
    MODEL = "llama3.1:8b"
    
    # Check if resume folder exists
    if not os.path.exists("resume"):
        st.error("Resume folder not found. Please create a 'resume' folder with your documents.")
        return None, None, None, None
    
    folders = glob.glob("resume/*")
    if not folders:
        st.warning("No folders found in resume directory. Please add some documents.")
        return None, None, None, None
    
    text_loader_kwargs = {'encoding': 'utf-8'}

    documents = []
    for folder in folders:
        if os.path.isdir(folder):  # Ensure it's a directory
            doc_type = os.path.basename(folder)
            try:
                loader = DirectoryLoader(
                    folder, 
                    glob="**/*.md", 
                    loader_cls=TextLoader, 
                    loader_kwargs=text_loader_kwargs
                )
                folder_docs = loader.load()
                for doc in folder_docs:
                    doc.metadata["doc_type"] = doc_type
                    documents.append(doc)
            except Exception as e:
                st.warning(f"Could not load documents from {folder}: {e}")
    
    if not documents:
        st.error("No documents found. Please add .md files to your resume folders.")
        return None, None, None, None

    # Split documents
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        add_start_index=True,
    )
    
    docs = text_splitter.split_documents(documents)
    
    # Initialize embeddings
    try:
        embedding = OllamaEmbeddings(model=MODEL)
    except Exception as e:
        st.error(f"Failed to initialize embeddings. Make sure Ollama is running and {MODEL} is installed: {e}")
        return None, None, None, None

    # Clear existing vector database if it exists
    if os.path.exists(DB_NAME):
        try:
            shutil.rmtree(DB_NAME)
        except Exception as e:
            st.warning(f"Could not clear existing database: {e}")

    # Create vector store
    try:
        vector_store = Chroma.from_documents(
            documents=docs,
            embedding=embedding,
            persist_directory=DB_NAME
        )
    except Exception as e:
        st.error(f"Failed to create vector store: {e}")
        return None, None, None, None

    # Initialize LLM
    try:
        llm = ChatOllama(
            model=MODEL,
            temperature=0.7,
            max_tokens=100
        )
    except Exception as e:
        st.error(f"Failed to initialize LLM. Make sure Ollama is running: {e}")
        return None, None, None, None

    # Create retriever
    retriever = vector_store.as_retriever(
        search_type="mmr",  # Changed from "mmr" as it might not be supported
        search_kwargs={"k": 10, "score_threshold" : 0.8},  # Removed score_threshold as it might cause issues
    )

    # Initialize memory and chain
    memory = ConversationBufferMemory(
        memory_key='chat_history', 
        return_messages=True,
        output_key='answer'
    )
    
    chain = ConversationalRetrievalChain.from_llm(
        llm=llm, 
        retriever=retriever, 
        memory=memory,
        return_source_documents=True
    )
    
    return chain, vector_store, embedding, llm

# Streamlit UI
st.set_page_config(page_title="Resume RAG Chatbot", page_icon="🤖")
st.title("📄 Resume RAG Chatbot")
st.markdown("Ask questions about the resume documents!")

# Initialize the model
if "chain" not in st.session_state:
    with st.spinner("Loading model and documents..."):
        chain, vector_store, embedding, llm = load_model()
        if chain is not None:
            st.session_state.chain = chain
            st.session_state.vector_store = vector_store
            st.session_state.embedding = embedding
            st.session_state.llm = llm
            st.success("✅ Model loaded successfully!")
        else:
            st.error("❌ Failed to load model. Please check your setup.")
            st.stop()

# Initialize chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("Ask me about the resume..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Get response from the chain
                response = st.session_state.chain({"question": prompt})
                bot_response = response['answer']
                
                # Display the response
                st.write(bot_response)
                
                # if 'distance' in response:
                #     st.write(f"*(Response generated with distance: {response['distance']:.4f})*")
                # # Optionally show source documents
                # if 'source_documents' in response and response['source_documents']:
                #     with st.expander("📚 Source Documents"):
                #         for i, doc in enumerate(response['source_documents']):
                #             st.write(f"**Source {i+1}:**")
                #             st.write(f"- **Type:** {doc.metadata.get('doc_type', 'Unknown')}")
                #             st.write(f"- **File:** {os.path.basename(doc.metadata.get('source', 'Unknown'))}")
                #             st.write(f"- **Content:** {doc.page_content[:200]}...")
                #             st.write("---")
                
            except Exception as e:
                bot_response = f"Sorry, I encountered an error: {str(e)}"
                st.error(bot_response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": bot_response})


