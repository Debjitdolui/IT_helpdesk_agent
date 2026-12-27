"""Local CLI runner for testing the IT Helpdesk Agent."""

from langchain_core.messages import HumanMessage

from graph import workflow


# def _extract_text(content) -> str:
#     """Return text whether the model returns a string or content blocks."""
#     if isinstance(content, str):
#         return content
#     if isinstance(content, list):
#         return "".join(
#                 block.get("text", "") if isinstance(block, dict) else str(block)
#                 for block in content
#             )
#     return str(content)
    

def main() -> None:
    print("IT Helpdesk Agent (Local Gemini Mode)")
    print("Type 'exit' or 'quit' to stop.\n")

    messages = []

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Exiting.")
            break

        messages.append(HumanMessage(content=user_input))
        prev_count = len(messages)

        result = workflow.invoke({"messages": messages})
        messages = result["messages"]
        print(messages[-1].content[0]['text'])
        # print(_extract_text(messages[-1].content))
        # print("\n--- Trace (new messages this turn) ---")
        # for message in messages[prev_count:]:
        #     message.pretty_print()
        # print("--------------------------------------\n")


if __name__ == "__main__":
    main()
