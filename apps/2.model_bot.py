from langchain_ollama import ChatOllama

model = ChatOllama(
    model="llama3.2:1b",
    temperature=0.2
)

while True:
    query = input("User: ")

    if query.lower() == "quit":
        print("Goodbye!")
        break

    response = model.invoke(query)
    print("AI:", response.content)