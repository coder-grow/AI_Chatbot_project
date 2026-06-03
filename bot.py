from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3")

print("Chatbot ready hai! (Exit karne ke liye 'quit' likhein)")

while True:
    user_input = input("Aapka sawal: ")
    if user_input.lower() == "quit":
        break
    response = llm.invoke(user_input)
    print("AI:", response)