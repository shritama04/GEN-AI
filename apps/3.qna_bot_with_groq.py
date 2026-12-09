#llm model
#tool- google search tool
#agent 
# memory
# streaming
# streamlit- web interface

from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

#all the packages required for the app
from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st

llm = ChatGroq(model="openai/gpt-oss-20b", streaming = True)
search = GoogleSerperAPIWrapper() #it is object
tools=[search.run]


if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history = []



agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt="You are a helpful conversational AI assistant."

    
)

print(st.session_state.memory)



# Building web interface
st.subheader("Quick Answer - Answers and thoughts to your questions")

for message in st.session_state.history:
    role=message["role"] 
    content=message["content"]
    st.chat_message(role).markdown(content)



query = st.chat_input("Ask Anything ?")
if query:
    st.chat_message("user").markdown(query)
    st.session_state.history.append({"role": "user", "content": query})


    response = agent.stream(
        {"messages":[{"role": "user", "content":query}]},
        {"configurable": {"thread_id": "1"}},#for memorizing history
         stream_mode = "messages"
    )

    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()

        message = ""

        for chunk in response:
            message = message + chunk[0].content
            space.write(message)

        st.session_state.history.append({"role": "ai", "content": message})

    