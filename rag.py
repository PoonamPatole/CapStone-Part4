import os
import ollama

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# Load Document.............................
def load_documents():
    docs = []
    folder = "documents"
    for file in os.listdir(folder):
        if file.endswith(".txt"):

            loader = TextLoader(os.path.join(folder, file))

            docs.extend(loader.load())

    return docs
documents = load_documents()

# Split documents in chunks...................
def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(

        chunk_size=500,

        chunk_overlap=100

    )

    return splitter.split_documents(documents)

# Generate embedding..............
def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(

        model_name="sentence-transformers/all-MiniLM-L6-v2"

    )

    vector_store = FAISS.from_documents(

        chunks,

        embeddings

    )

    return vector_store

# Retrieval............................
def retrieve_documents(query, vector_store):

    results = vector_store.similarity_search(query, k=3)

    return results

# ollama call................................
def ask_llm(prompt):

    response = ollama.generate(
        model="llama3.2:latest",
        prompt=prompt
    )

    return response["response"]
# Generate the ollama answer feedback......................
def generate_answer(query, retrieved_docs):

    context = "\n\n".join([doc.page_content for doc in retrieved_docs])

    prompt = f"""
You are a Meesho customer support assistant.

Use ONLY the information provided in the context.

If the answer is not present in the context, reply exactly:

"I don't have enough information in the provided documents."

Do not make up information.

Context:
{context}

Question:
{query}

Answer:
"""

    return ask_llm(prompt)
# Build everything......................
documents = load_documents()
print("Documents Loaded:", len(documents))

for i, doc in enumerate(documents):
    print(f"\nDocument {i+1}:")
    print("Length:", len(doc.page_content))
    print(doc.page_content[:200])   # Print first 200 characters
print("Documents Loaded:", len(documents))

chunks = split_documents(documents)

print("Chunks Created:", len(chunks))

vector_store = create_vector_store(chunks)

print("Vector Store Created Successfully")

query = "How many days do I have to exchange a product?"

retrieved_docs = retrieve_documents(query, vector_store)

print("\nRetrieved Chunks:\n")

queries = [
    "How many days do I have to exchange a product?",
    "How long does a refund take?",
    "Can I change my delivery address?",
    "What payment methods are accepted?",
    "Can I cancel my order after it is shipped?"
]

for query in queries:
    print("\n" + "=" * 60)
    print("Question:", query)

    retrieved_docs = retrieve_documents(query, vector_store)

    print("\nRetrieved Chunks:")
    for i, doc in enumerate(retrieved_docs, start=1):
        print(f"\nChunk {i}:")
        print(doc.page_content)

    answer = generate_answer(query, retrieved_docs)

    print("\nGenerated Answer:")
    print(answer)