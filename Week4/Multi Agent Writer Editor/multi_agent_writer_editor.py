from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

# local model for both agents
model = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.7,
    num_predict=500,
)

# Agent 1: Writer - just focuses on getting a decent draft down
WRITER_SYSTEM_PROMPT = """You are a Writer agent. Your job is to draft clear,
engaging content on the topic you're given. Aim for about 150-200 words.
Focus on getting good ideas down with a reasonable structure - don't worry
about it being perfect, an Editor will review and improve it after you."""

# Agent 2: Editor - reviews the Writer's draft and improves it
EDITOR_SYSTEM_PROMPT = """You are an Editor agent. You review drafts written
by another AI (the Writer) and improve them. Focus on:
- clarity and conciseness (cut redundant or vague sentences)
- fixing any weak, generic, or unsupported claims
- improving flow between ideas
- tightening word choice

Return your response in this exact format:

IMPROVED DRAFT:
<the improved version>

CHANGES MADE:
- <short bullet for each meaningful change and why>
"""


# agent 1 - drafts content on a topic
def run_writer(topic):
    messages = [
        SystemMessage(content=WRITER_SYSTEM_PROMPT),
        HumanMessage(content=f"Write about: {topic}"),
    ]
    response = model.invoke(messages)
    return response.content


# agent 2 - takes the writer's draft and improves it
def run_editor(topic, draft):
    prompt = f"Topic: {topic}\n\nDraft to review:\n{draft}"
    messages = [
        SystemMessage(content=EDITOR_SYSTEM_PROMPT),
        HumanMessage(content=prompt),
    ]
    response = model.invoke(messages)
    return response.content


# runs the full two-agent pipeline on one topic
def run_pipeline(topic):
    print(f"\n{'=' * 70}\nTOPIC: {topic}\n{'=' * 70}")

    print("\n--- Agent 1 (Writer) draft ---")
    draft = run_writer(topic)
    print(draft)

    print("\n--- Agent 2 (Editor) output ---")
    edited = run_editor(topic, draft)
    print(edited)

    return draft, edited


# two different topics to compare
topics = [
    "Why cloud computing matters for small businesses",
    "The benefits of daily walking for mental health",
]

if __name__ == "__main__":
    results = []
    for topic in topics:
        draft, edited = run_pipeline(topic)
        results.append({"topic": topic, "draft": draft, "edited": edited})

    print(f"\n{'=' * 70}\nDONE - {len(results)} topics run through the pipeline\n{'=' * 70}")
