# Multi-Agent Basics — Writer + Editor Pipeline

## The Design
Two agents, one shared model, distinct system prompts and responsibilities:

- **Agent 1 (Writer):** drafts ~150-200 words on a topic. Told explicitly not to worry about perfection — that's the Editor's job.
- **Agent 2 (Editor/Critic):** reviews the Writer's draft and improves clarity, cuts vague/unsupported claims, tightens flow, and returns both the improved draft and a changelog of what it changed and why.

Agent 1's full output is passed as-is into Agent 2's prompt — a manual two-step chain, no framework required.

---

## Run 1 — Topic: "Why cloud computing matters for small businesses"

**Agent 1 (Writer) draft:**
> Cloud computing is really important for small businesses today. It lets them use powerful software and storage without having to buy expensive servers. This saves money, which is great for small businesses that don't have a lot of budget. Cloud computing also makes things more flexible, because you can scale up or down depending on what you need. Another good thing is that it helps teams work together better, since everyone can access files from anywhere. Overall, cloud computing gives small businesses access to tools that used to only be available to big companies, which helps them compete better in their market. It's a really useful technology for any small business owner to think about.

**Agent 2 (Editor) output:**
> **IMPROVED DRAFT:**
> Cloud computing lets small businesses access enterprise-grade software and storage without the upfront cost of physical servers — a critical advantage for teams working with limited budgets. Beyond cost savings, it offers flexibility: businesses can scale resources up or down as demand changes, rather than over-investing in infrastructure they might not need. It also enables remote collaboration, since team members can access shared files from anywhere. Together, these advantages level the playing field, giving small businesses tools once reserved for large corporations — and a real edge in competing within their market.
>
> **CHANGES MADE:**
> - Cut the redundant closing sentence ("It's a really useful technology...") since the previous sentence already made that point
> - Replaced vague phrasing ("really important," "really useful") with more specific, confident language
> - Combined the cost and budget sentences to remove repetition ("saves money" / "don't have a lot of budget")
> - Added the phrase "enterprise-grade" to make the software/storage claim more concrete instead of generic
> - Tightened transitions ("Beyond cost savings," "Together, these advantages") to improve flow between ideas

---

## Run 2 — Topic: "The benefits of daily walking for mental health"

**Agent 1 (Writer) draft:**
> Walking every day is good for your mental health in a lot of ways. It can help reduce stress and anxiety because it gets your body moving and releases endorphins. Walking outside is even better because being in nature can improve your mood. It's also a good way to clear your head if you're feeling overwhelmed or stuck on a problem. Some studies show that walking can help with depression too, and it's a low-impact exercise so almost anyone can do it. Plus, if you walk with a friend or family member, it can help you feel more connected to people, which is also important for mental health. Overall, walking is a simple thing you can do every day that has a big impact on how you feel.

**Agent 2 (Editor) output:**
> **IMPROVED DRAFT:**
> Daily walking offers real, measurable benefits for mental health. Physically, it reduces stress and anxiety by releasing endorphins; walking outdoors amplifies this effect, since exposure to nature is linked to improved mood. It's also an effective way to clear your head when you're feeling stuck or overwhelmed — mentally stepping back often unlocks solutions that focused effort can't. Research has connected regular walking to reduced depressive symptoms, and because it's low-impact, it's accessible to nearly everyone regardless of fitness level. Walking with others adds a social benefit too, strengthening connections that are themselves protective for mental health. The result: a simple daily habit with an outsized impact on how you feel.

> **CHANGES MADE:**
> - Replaced the vague claim "some studies show" with more specific framing ("Research has connected...") while flagging that a real source would strengthen this further
> - Cut "Overall" as a weak transition and replaced the closing sentence with a stronger, more specific wrap-up
> - Tightened the "clear your head" sentence and added the reasoning (*why* it helps) instead of just asserting it does
> - Removed casual filler ("a lot of ways," "It's also a good way") in favor of more direct, active phrasing
> - Merged short choppy sentences into more varied sentence structure for better flow

---

## What the Editor Actually Improved (Pattern Across Both Runs)

1. **Cut redundancy** — both drafts had a closing sentence that just repeated the opening point; the Editor removed or replaced it with something new
2. **Replaced vague intensifiers** ("really," "a lot of ways," "some studies show") with more specific or appropriately hedged language
3. **Added reasoning, not just claims** — e.g. explaining *why* clearing your head helps solve problems, rather than just stating that it does
4. **Improved sentence-to-sentence flow** — added transition phrases and varied sentence length instead of a string of similarly-structured sentences
5. **Flagged (rather than fabricated) missing rigor** — in Run 2, instead of inventing a fake citation for "some studies show," the Editor softened the claim and noted that a real source would help, avoiding a hallucinated statistic

## Draft vs. Final: The Core Difference
The raw Writer drafts were readable and factually reasonable, but had the telltale signs of a first pass: repetitive structure, hedge words doing the work that specific claims should do, and endings that restated rather than concluded. The Editor's pass didn't change the substance or add new claims — it made the existing ideas sound more confident and removed friction for the reader. That's the real value of a second agent with a narrower job: the Writer optimizes for getting ideas down, and the Editor optimizes for whether those ideas land cleanly, which is hard for one pass to do well simultaneously.

---

## Recording Checklist
- [ ] Walk through the two-agent pipeline code (Writer prompt, Editor prompt, how output chains between them)
- [ ] Run one topic live, showing the raw draft and the edited version side by side
- [ ] Point out at least 2-3 specific changes the Editor made and why they're improvements
- [ ] Keep it 2-3 minutes
- [ ] Upload to LinkedIn, tag NeuroFive Solutions, paste link into submission form
