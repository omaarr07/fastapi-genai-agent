from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from langserve import add_routes
from langchain_groq import ChatGroq  
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper

search=GoogleSerperAPIWrapper()

tools=[search.run]
llm=ChatGroq(model="openai/gpt-oss-120b")
prompt="YOu are an assistant and can search google for queries "

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=prompt,
)

# app=FastAPI(title="My AI Agent"
# )
# add_routes(
#     app,agent,path="/agent"
# )
 

