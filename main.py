
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama



load_dotenv() # check for .env and load all variables



def main():


    print("Hello from lang-prac!")
    # print(os.environ.get("OPENAI_API_KEY"))

    information = """ 
Elon Reeve Musk is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of December 2026, Forbes estimates his net worth to be $858.9 billion.

Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company.

Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal.

In 2002, Musk became an American citizen and founded SpaceX, a space technology company, also becoming its CEO and chief engineer. Musk joined Tesla as an angel investor in 2004 and became its CEO and product architect in 2008. 

In 2015, Musk co-founded OpenAI to advance artificial intelligence (AI) research, but later left; his growing discontent with the organization's direction and leadership in the 2020s AI boom led him to establish xAI, which became a subsidiary of SpaceX in 2026. 

In 2022, he acquired the social media company Twitter and made significant changes, including re-establishing it as X Corp. and rebranding its social networking service as X in 2023. 

"""


    summary_template = """ given the information {information} about a person I want you to create:
    1. A short Summary
    2. 2 interesting facts about them
    """


    summary_prompt_template = PromptTemplate(input_variables=["information"],
                                      template=summary_template)


    # LLM model init.
    llm = ChatOllama(model="llama3.2:3b",temperature=0)


    # creating a chain with 2 components
    # accesses the info. adds it to prompt and makes into a prompt string which is fed to the model
    # the resulting string is called "Runnable Object"

    chain = summary_prompt_template | llm 



    # get the response from LLM (execute)
    response = chain.invoke(input={"information":information})

    print(response.content)

if __name__ == "__main__":
    main()
 