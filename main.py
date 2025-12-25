from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI # To connect to openai API
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()  # Load environment variables from .env file

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic aarithmetic calculations with numbers."""
    print("Tool is working...")
    return "The sum of {} and {} is {}".format(a, b, a + b)

def main(): # Inside this I'm going to initialize the chat bot and AI agent
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )


    # model = ChatOpenAI(temperature=0) # Define the model (temperature=0 => No randomness in responses)

    tools = [{
        "type": "function",
        "name": "calculator",
        "description": "Useful for performing basic aarithmetic calculations with numbers.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "float",
                    "description": "A number to perform calculation on",
                },
                "b": {
                    "type": "float",
                    "description": "Another number to perform calculation on",
                },
            },
            "required": ["a","b"],
        },
    }] # List to hold tools for the agent

    # agent_executor = create_react_agent(model, tools) # Create the agent with the model and tools

    print("Welcome! I'm your AI Agent assistant. Type 'exit' to quit.")
    print("You can ask me to perform calculation or chat with me.")

    while True:
        user_input = input("\nYou: ").strip() # Get user input
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        
        
        response = client.responses.create(
            model="xiaomi/mimo-v2-flash:free",
            input=user_input,
            # tools=tools,
            # stream=True
        )
        
        print("\nAssistant: " + response.output_text)
        # for chunk in agent_executor.stream({"messages": [HumanMessage(content=user_input)]}):  # Chunks are parts of a response coming from the agent
        #     if "agent" in chunk and "messages" in chunk["agent"]:
        #         for message in chunk["agent"]["messages"]:
        #             print(message.content, end="")  # Print the content of the assistant's message
        # print()

if __name__ == "__main__":  # Python convention to run the main function
    main()