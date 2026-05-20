from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_mistralai import MistralAIEmbeddings
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

embeddings = MistralAIEmbeddings(model = "mistral-embed")

vector_store = Chroma(
    persist_directory= "chroma_db",
    embedding_function = embeddings,
)

retriever = vector_store.as_retriever(
    search_type = "mmr",
    search_kwargs = {
        "k" : 4,
        "fetch_k":10,
        "lambda_mult" :0.5
    }

)

llm = ChatMistralAI(model  = "mistral-small-2506")

prompt = ChatPromptTemplate.from_messages([
    ("system", """
               You are a helpful AI agent that receives a context and query and by using that context answer that query that the user gave you
            and you dont know the answer then print "I dont Know"
    """),
     ("human", """
               context : {context}
               query : {query} 
    """)
])

while True:
    query = input("Enter yout query : ")
    if query == '0':
        break

    docs = retriever.invoke(query)
    
    context = "\n\n".join([
        doc.page_content for doc in docs
    ])

    final_prompt = prompt.invoke({
        "context" : context,
        "query" : query
    } )


    response = llm.invoke(final_prompt)
    print(f"\n AI: {response.content}")
