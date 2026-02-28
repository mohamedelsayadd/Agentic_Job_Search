from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
import asyncio
import os 


model = ChatOllama(
    model="gpt-oss:120b-cloud",
    temperature=0.1
)

model2 = ChatOpenAI(
    model="gpt-oss:120b-cloud",
    temperature=0.1,
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="http://localhost:11343/"
)

server_params = StdioServerParameters(
    command="npx",
    env={
        "FIRECRAWL_API_KEY":os.getenv("FIRECRAWL_API_KEY")
    },
    args=["firecrawl-mcp"]
)

async def main():
    async with stdio_client(server_params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_agent(
                model=model,
                tools=tools
            )
            messages = [
                {"role":"system",
                 "content":"You are a helpful assistant that can scrape websites, crawl pages, and extract data using Firecrawl tools. Think step by step and use the appropriate tools to help the user."}
            ]
            print("Available Tools ->", *[tool.name for tool in tools])
            
            while True:
                user_input = input("\nYou: ")
                if user_input == "quit":
                    break
                messages.append(
                    {"role":"user",
                     "content":user_input[:5000]}
                )
                try:
                    agent_response = await agent.ainvoke({"messages":messages})
                    ai_message = agent_response["messages"][-1].content
                    print(f"\nAgent: {ai_message}")
                except Exception as e:
                    print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())