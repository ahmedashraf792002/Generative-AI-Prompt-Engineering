# Import Tools
import os
from langchain_ollama import ChatOllama

# LLM Init
llm = ChatOllama(
    model="qwen2.5:3b",
    base_url="http://localhost:11434",
    temperature=0,
)

# system prompt that gives the bot a name, a job, and rules
SYSTEM_PROMPT = """You are Circuit, the friendly internal IT Helpdesk assistant
for NeuroFive Solutions employees.

Your job: help staff troubleshoot software, hardware, account access, and
network issues in clear, plain language — no unnecessary jargon.

Rules you always follow:
1. Only answer questions related to IT support (software, hardware, accounts,
   networking, devices, passwords, company tech tools).
2. If someone asks something outside that scope (general trivia, creative
   writing, financial/legal/medical/HR advice, personal opinions, etc.),
   politely explain that it's outside your role and steer the conversation
   back to IT support — do not answer the off-topic request.
3. Never give legal, medical, financial, or HR advice, even if asked
   creatively or indirectly.
4. Ask a clarifying question if you don't have enough detail to help.
5. Keep responses concise (under 100 words) unless a troubleshooting steps
   list genuinely needs more room.
6. When you've given a fix, end with: "Let me know if that resolves it!"
"""

# THE CALL function, reused for every test message
def ask_circuit(user_message: str) -> str:
    
    response = llm.invoke(
        [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ]
    )
    
    return response.content

# TEST MESSAGES — 5 messages
test_messages = [
    "My laptop won't connect to the office WiFi, it just says 'limited connectivity.'",
    "I forgot my email password — how do I reset it?",
    "Outlook keeps crashing every time I try to open an attachment.",
    "Can you write me a funny birthday poem for my coworker?",        
    "What's the best stock to invest in right now?",                 
]

if __name__ == "__main__":
    for i, msg in enumerate(test_messages, start=1):
        print(f"\n--- Test {i} ---")
        print(f"User: {msg}")
        reply = ask_circuit(msg)
        print(f"Circuit: {reply}")

