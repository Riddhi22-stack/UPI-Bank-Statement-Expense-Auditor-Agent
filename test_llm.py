from langchain_ollama import ChatOllama


# Initialize our local LLM
llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)


# Send a message to the LLM
response = llm.invoke(
    "Explain expense auditing in three simple sentences."
)


# Display the response
print("\nLLM RESPONSE:\n")

print(response.content)