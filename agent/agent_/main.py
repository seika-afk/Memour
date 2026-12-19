import asyncio
from agent.agent_.graph.main_graph import initiate_graph



if __name__ == "__main__":
    app,runtime_config= asyncio.run(initiate_graph())

    while True:

        user_input = input("> ")

        if user_input.strip().lower() == "q":
            break

        if not user_input.strip():
            continue

        result = await app.ainvoke(
            {
                "messages": [
                    {"role": "user", "content": user_input}
                ]
            },
            config=runtime_config,
        )

        print("AI:", result["messages"][-1].content)
