from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

openai_client = OpenAI()

# vector embeddings
embedding_model = OpenAIEmbeddings(
    model = "text-embedding-3-large"
)

vector_db = QdrantVectorStore.from_existing_collection(
    url = "http://localhost:6333",
    collection_name = "analyzable_rag",
    embedding = embedding_model,
)

def process_query(query : str):
    print("Searching Chunks: ", query)
    
    search_results = vector_db.similarity_search(
    query = query)
    
    context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in search_results])
    
    SYSTEM_PROMPT = f""" 
       You are a financial analyst AI assistant. 
    - Provide only the most important economic indicators, trends, and financial KPIs. 
    - Format the answer in numbered points with page numbers. 
    - Avoid repeating the same information. 
    - Use concise language suitable for an analyst report.
    Context: {context}
    """
    
    response = openai_client.chat.completions.create(
    model = "gpt-4o-mini",
    messages = [
        { "role" : "system", "content" : SYSTEM_PROMPT},
        { "role" : "user", "content" : query} 
        ]
        )
    
    print(f"Response: {response.choices[0].message.content}")
    return response.choices[0].message.content

    
 