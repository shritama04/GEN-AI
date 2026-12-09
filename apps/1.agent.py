from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langgraph.checkpoint.memory import MemorySaver

model = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

search = DuckDuckGoSearchRun()
memory=MemorySaver()

agent = create_agent(
    model=model,
    tools=[search],
    checkpointer=memory,
    system_prompt="""You are a helpful conversational AI assistant.

    - For greetings, respond naturally and briefly.
    - For general questions, answer directly.
    - Use the search tool only when you need current information from the internet.
    - Never output Python code unless the user specifically asks for code.
    - Never invent search results."""
)


while True:
    query = input("user: ")
    if query.lower() == "quit":
        print("Good bye")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": "What is the capital of France?"}
        ]
    }, {"configurable": {"thread_id": "1"}})

    print("AI:", response["messages"][-1].content) 