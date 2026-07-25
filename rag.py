from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import ollama
# Load all text documents
loader = DirectoryLoader(
    "documents",
    glob="*.txt",
    loader_cls=TextLoader
)

documents = loader.load()

print(f"Loaded {len(documents)} documents")
# Split document in chunks...............
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")
# Create embeddings....................
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
# Create FAISS vector store.................
vectorstore = FAISS.from_documents(
    chunks,
    embedding_model
)
print("Vector store created successfully!")
# Create Retriver................
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
queries = [
    "Who won the first IPL season?",
    "What is the Impact Player rule?",
    "How many overseas players are allowed in a team?",
    "Which teams have won multiple IPL titles?",
    "How does the IPL playoff system work?"
]

for query in queries:

    print("=" * 70)
    print("Question:", query)

    retrieved_docs = retriever.invoke(query)

    print("\nRetrieved Chunks:\n")

    context = ""

    for i, doc in enumerate(retrieved_docs, start=1):
        print(f"Chunk {i}:")
        print(doc.page_content)
        print("-" * 60)

        context += doc.page_content + "\n"

    prompt = f"""
You are an IPL expert.

Answer ONLY using the information provided below.

Context:
{context}

Question:
{query}

If the answer is not found, say:
'I could not find this information in the provided documents.'
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nGenerated Answer:\n")
    print(response["message"]["content"])
    print("\n")