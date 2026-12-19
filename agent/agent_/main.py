
import asyncio

from agent.agent_.graph.main_graph import initiate_graph
from langchain_openai.chat_models.base import OpenAIInvalidRequestError


async def chat():
    app, runtime_config = await initiate_graph()

    while True:
        user_input = input("\n> ").strip()

        if user_input.lower() == "q":
            break

        if not user_input:
            continue

        print("\nAI: ", end="", flush=True)

        try:
            async for message_chunk, metadata in app.astream(
                {
                    "messages": [
                        {"role": "user", "content": user_input}
                    ]
                },
                config=runtime_config,
                stream_mode="messages",
            ):
                # Only display chatbot output, not tool-call chunks.
                if metadata.get("langgraph_node") != "chatbot":
                    continue

                content = message_chunk.content

                if isinstance(content, str) and content:
                    print(content, end="", flush=True)

            print()

        except OpenAIInvalidRequestError as e:
            print("\n\nLLM Request Error:")
            print("Message:", e)
            print("Body:", e.body)

        except Exception as e:
            print(f"\n\nError: {type(e).__name__}: {e}")


if __name__ == "__main__":
    asyncio.run(chat())
