
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
from langchain.prompts.prompt import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from langchain import hub
from tools.tools import get_profile_url_tavily

load_dotenv()


def lookup(name: str) -> str:
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,
    )

    summary_template = """
    give the full name of {name_of_person} I want you to give the thier linkedin profile url    
    Your answer should be a valid linkedin profile url
    """

    prompt_template = PromptTemplate(
        input_variables=["name_of_person"],
        template=summary_template
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google 4 linkedin profile page",
            func=get_profile_url_tavily,
            description="Use this tool when you need to get the linkedin profile url of a person",
        )
    ]

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(
        llm=llm,
        prompt=react_prompt,
        tools=tools_for_agent,
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools_for_agent,
        verbose=True
    )

    result = agent_executor.invoke(
        input={
            "input": prompt_template.format_prompt(name_of_person=name)
        }
    )

    linkedin_profile_url = result.get("output")
    return linkedin_profile_url

if __name__ == "__main__":
    linkedin_url = lookup(name="Samrat Pulluri")
    print(linkedin_url)