
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
# from tavily import TavilyClient
from langchain_tavily import TavilySearch


load_dotenv()

# tavily = TavilyClient()


# @tool
# def search(query:str) -> str:

#     """ 
#     Tool that searches over the internet
#     Args:
#         query: The query to search for
#     Returns:
#         The search result
#     """

#     print(f"Searching for {query}")
#     return tavily.search(query=query)



llm = ChatOllama(model="llama3.2:3b")
tools = [TavilySearch()]

agent = create_agent(model = llm, tools=tools)



def main():
    print("Hello from lang-prac!")
    result = agent.invoke({"messages":HumanMessage(content = "Search for 3 job postings for an ai engineerusing langchain in bangalore and list their details")})
    print(result)

if __name__ == "__main__":
    main()
