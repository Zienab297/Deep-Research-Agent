import asyncio

from research import config  # keep before anything that imports cognee
from research.generation.answer import ask
from research.generation.prompt import build_messages

QUESTION = "What peak demand does the demand meter capture show?"


async def main() -> None:
    answer = await ask(QUESTION, top_k=5)
    for message in build_messages(QUESTION, answer.chunks):
        print(message["content"])
    print("\n=== Model reply ===")
    print(answer.text if hasattr(answer, "text") else answer)


if __name__ == "__main__":
    asyncio.run(main())