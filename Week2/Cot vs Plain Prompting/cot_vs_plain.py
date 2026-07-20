# Import Tools
import os
from langchain_ollama import ChatOllama

# LLM Init
llm = ChatOllama(
    model="qwen2.5:3b",
    base_url="http://localhost:11434",
    temperature=0,
)

# The problem — a sequential-percentage business math question.
# and "profit margin" is easy to compute against the wrong base number.
# Correct answer: $60 marked-up -> $45 final price -> $5 profit -> 11.1% margin.
PROBLEM = (
    "A store buys a jacket for $40. They mark it up by 50%, then later offer "
    "a 25% discount on the marked-up price. What is the final selling price, "
    "and what is the store's profit margin percentage on the final price?"
)

def ask(prompt: str, system: str = None, max_tokens: int = 500) -> str:
    
    response = llm.invoke(
        [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]
    )
    
    return response.content

def main():
    # Run 1: plain, direct prompt — no reasoning instruction, no persona
    print("=" * 70)
    print("RUN 1 — Plain Prompt")
    print("=" * 70)
    print(f"Prompt:\n{PROBLEM}\n")
    plain_answer = ask(PROBLEM)
    print(f"Answer:\n{plain_answer}\n")

    # Run 2: Chain-of-Thought + persona
    cot_system = "You are an expert accountant who is meticulous about showing your work."
    cot_prompt = f"Think step-by-step before answering.\n\n{PROBLEM}"

    print("=" * 70)
    print("RUN 2 — Chain-of-Thought + Persona Prompt")
    print("=" * 70)
    print(f"System: {cot_system}")
    print(f"Prompt:\n{cot_prompt}\n")
    cot_answer = ask(cot_prompt, system=cot_system)
    print(f"Answer:\n{cot_answer}\n")

    # Side-by-side summary
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print("Known-correct answer: $45 final price, 11.1% profit margin.\n")
    print("Compare each answer above against that to check correctness,")
    print("and compare clarity: does Run 2 show its work step-by-step")
    print("in a way Run 1 doesn't?")


if __name__ == "__main__":
    main()

