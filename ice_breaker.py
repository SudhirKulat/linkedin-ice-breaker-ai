from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama


from third_parties.linkedin import scrape_linkedIn_profile
from agents.linkedin_lookup_agent import lookUp as linkedin_lookup_agent

def ice_break_with(name: str) -> str:
    linkedin_user_url = linkedin_lookup_agent(name=name);
    linkedin_data = scrape_linkedIn_profile(ln_profile_url= linkedin_user_url, mock= True)
    print('users', linkedin_user_url)
    summary_prompt = """
        given the linkedin information {information} about person, i want you to create:
        1. a short summary 
        2. two interesting facts about them
        """
    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_prompt)
    # llm= ChatOpenAI(temperature=0, model_name='gpt-3.5-turbo')
    llm = ChatOllama(model="llama3.2")
    chain = summary_prompt_template | llm
    res = chain.invoke(input={'information': linkedin_data})
    print('final result', res)

if __name__ == '__main__':
    load_dotenv()
    print("Ice breaker enter")
    ice_break_with(name = 'sudhir kulat')
