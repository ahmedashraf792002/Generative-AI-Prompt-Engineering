from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

DOCUMENT_PATH = "sample-document-remote-work-policy.md"  

client = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
    num_predict=400,  
)

# 1. LOAD + CHUNK 
def load_and_chunk(path: str):
    loader = TextLoader(path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=80)
    return splitter.split_documents(docs)

# 2. EMBED + INDEX
def build_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return FAISS.from_documents(chunks, embeddings)

# 3. RETRIEVE + GENERATE 
def answer_question(vector_store, question: str, k: int = 3):
    relevant_chunks = vector_store.similarity_search(question, k=k)
    context = "\n\n---\n\n".join(c.page_content for c in relevant_chunks)

    system_prompt = (
        "You are a document Q&A assistant. Answer the user's question using "
        "ONLY the context provided below. If the answer is not contained in "
        "the context, say clearly: 'This isn't covered in the document.' "
        "Do not use outside knowledge or make assumptions.\n\n"
        f"CONTEXT:\n{context}"
    )

    response = client.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=question),
    ])

    answer = response.content
    sources = [c.page_content[:80] + "..." for c in relevant_chunks]
    return answer, sources

# 4. TEST QUESTIONS 
test_questions = [
    "How many days per week do employees need to work from the office?",
    "What is the equipment stipend for new hires, and how long do they have to claim it?",
    "How many weeks of paid parental leave does a secondary caregiver get?",
    "What is the annual learning and development budget per employee?",
    "What is the company's policy on remote work stipends for employees in Germany?",  
]

if __name__ == "__main__":
    print("Loading and chunking document...")
    chunks = load_and_chunk(DOCUMENT_PATH)
    print(f"Created {len(chunks)} chunks.\n")

    print("Building vector index...")
    vector_store = build_vector_store(chunks)
    print("Index ready.\n")

    for i, q in enumerate(test_questions, start=1):
        print(f"\n--- Question {i} ---")
        print(f"Q: {q}")
        answer, sources = answer_question(vector_store, q)
        print(f"A: {answer}")
        print(f"[Retrieved from: {sources}]")