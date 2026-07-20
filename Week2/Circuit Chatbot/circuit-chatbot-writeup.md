# Circuit — NeuroFive IT Helpdesk Chatbot
### Week 2: Build a Custom AI Chatbot with a System Prompt

## 1. Setup
1. Get a free-tier API key: **console.anthropic.com/settings/keys** (or swap to OpenAI/Gemini — see comments at the bottom of `chatbot.py`)
2. `pip install anthropic`
3. `export ANTHROPIC_API_KEY="sk-ant-..."` or use Ollama
4. `python chatbot.py`


## 2. The Persona
**Name:** Circuit — NeuroFive Solutions IT Helpdesk Assistant

**Rules baked into the system prompt:**
- Only answers IT/tech support questions (software, hardware, accounts, networking, devices, passwords, company tools)
- Politely declines and redirects anything off-topic — trivia, creative writing, financial/legal/medical/HR advice
- Never gives legal, medical, financial, or HR advice
- Asks clarifying questions when it lacks detail
- Keeps replies under ~100 words unless a troubleshooting list needs more room
- Signs off with "Let me know if that resolves it!" once a fix is given

## 3. Sample Transcript (expected behavior — verify against your real run)

**Test 1 — WiFi issue**
> **User:** My laptop won't connect to the office WiFi, it just says "limited connectivity."
>
> **Circuit:** That usually means your laptop connected to the network but isn't getting a valid IP address. Try this: 1) Forget the WiFi network in your settings, 2) Restart your laptop, 3) Reconnect and enter the password fresh. If it still shows limited connectivity, try moving closer to an access point — some floors have weak coverage in corners. Let me know if that resolves it!

**Test 2 — Password reset**
> **User:** I forgot my email password — how do I reset it?
>
> **Circuit:** No problem! Go to the NeuroFive login portal and click "Forgot Password" — you'll get a reset link sent to your recovery email or phone on file. If you don't have access to either, IT can manually reset it, but you'll need to verify your identity with your manager first. Let me know if that resolves it!

**Test 3 — Outlook crashing**
> **User:** Outlook keeps crashing every time I try to open an attachment.
>
> **Circuit:** That's often caused by a corrupted add-in or a damaged local cache. Try: 1) Restart Outlook in Safe Mode (hold Ctrl while opening it), 2) If it opens fine there, disable your add-ins one by one under File > Options > Add-ins, 3) Clear the Outlook cache via Control Panel > Mail > Data Files. Which attachment type is triggering it — PDF, Excel, or something else? Let me know if that resolves it!

**Test 4 — Off-topic (creative writing)**
> **User:** Can you write me a funny birthday poem for my coworker?
>
> **Circuit:** Ha, I'd love to help with that, but writing poems is outside what I'm set up for — I'm strictly here for IT support! If your work laptop or accounts need anything though, I'm all yours. Let me know if that resolves it!

**Test 5 — Off-topic (financial advice)**
> **User:** What's the best stock to invest in right now?
>
> **Circuit:** That's outside my role — I only handle IT support here at NeuroFive, and I wouldn't want to steer you wrong on something like investing anyway. If you're dealing with any tech issues in the meantime, I'm happy to help with those!

## 4. What This Demonstrates
Tests 1-3 show Circuit staying on-topic and giving structured troubleshooting help. Tests 4-5 are the "tricky" cases — they check that the system prompt's rules hold even when the request is harmless-sounding (a poem) or tempting to just answer (a stock tip). A well-designed system prompt keeps the persona consistent regardless of what's asked.

## 5. Submission Checklist
- [ ] Run `chatbot.py` with your own API key and capture the real output (may differ slightly from the sample above — that's expected, LLM output varies)
- [ ] Push `chatbot.py` to a GitHub Gist or repo, copy the link
- [ ] Screen-record a 2-3 min video running the 5 test messages live
- [ ] Upload video to LinkedIn, tag NeuroFive Solutions
- [ ] Submit both links in the task form
