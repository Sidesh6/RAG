import os
import warnings
from langchain_community.document_loaders import DirectoryLoader, Docx2txtLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore")

# Step 1: Load documents from input folder
print("Loading documents from input folder...")
loader = DirectoryLoader('input/', glob="**/*.docx", loader_cls=Docx2txtLoader)
documents = loader.load()
print(f"Loaded {len(documents)} document(s)")

# Step 2: Split documents into chunks
print("Splitting documents into chunks...")
text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
split_docs = text_splitter.split_documents(documents)
print(f"Created {len(split_docs)} chunks")

# Step 3: Create embeddings
print("Creating embeddings...")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Step 4: Build vector store
print("Building vector store...")
vectorstore = FAISS.from_documents(split_docs, embeddings)

# Step 5: Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# Step 6: Create generator (LLM)
print("Loading LLM model...")
llm = HuggingFacePipeline.from_model_id(
    model_id="gpt2",
    task="text-generation",
    device=-1,  # Use CPU
    model_kwargs={},
    pipeline_kwargs={"temperature": 0.7, "max_new_tokens": 100, "top_p": 0.9, "do_sample": True}
)

# Function to query the RAG model
def query_rag(question):
    print(f"\n{'='*70}")
    print(f"Question: {question}")
    print(f"{'='*70}")
    
    # Retrieve relevant documents
    retrieved_docs = retriever.invoke(question)
    
    print(f"\nRetrieved {len(retrieved_docs)} relevant document(s):")
    if retrieved_docs:
        for i, doc in enumerate(retrieved_docs, 1):
            print(f"\n[Document {i} Match]")
            print(f"{doc.page_content[:300]}...")  # Show first 300 chars
    else:
        print("No relevant documents found")
    
    # Create context from retrieved documents
    context = "\n---\n".join([doc.page_content[:500] for doc in retrieved_docs])  # Limit context size
    
    # Generate answer using LLM with simpler prompt
    prompt = f"""Context: {context}

Q: {question}

A:"""
    
    print("\n" + "-"*70)
    print("Answer from LLM:")
    print("-"*70)
    try:
        response = llm.invoke(prompt)
        # Extract just the answer part after "A:"
        answer = response.split("A:")[-1].strip() if "A:" in response else response.strip()
        print(answer[:500])  # Print first 500 chars
    except Exception as e:
        print(f"Error generating answer: {str(e)}")
    print(f"{'='*70}")

# Example queries
if __name__ == "__main__":
    # query_rag("Summarize the main points from the documents in the input folder.")
    # query_rag("What information do the documents provide about the topic they cover?")
    # query_rag("Give me a concise answer based on the retrieved document content.")
    query_rag("Give me a concise answer based on the advantages of the 3-4-3 RAG Formation.")