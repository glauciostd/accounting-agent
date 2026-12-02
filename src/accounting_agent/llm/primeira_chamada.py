from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from accounting_agent.config import OPENAI_API_KEY, MODEL_NAME

llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=OPENAI_API_KEY,
    max_tokens=300
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um contador."),
    ("human", "Classifique: {descricao}")
])

chain = prompt | llm

resposta = chain.invoke(
    {"descricao": "papel e toner, R$ 480"}
)

print(resposta.content)
