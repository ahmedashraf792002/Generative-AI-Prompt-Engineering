# Chain-of-Thought & Persona Prompting — Before/After

## The Problem (business math, sequential percentages)

> A store buys a jacket for $40. They mark it up by 50%, then later offer a 25% discount on the marked-up price. What is the final selling price, and what is the store's profit margin percentage on the final price?

This is a good stress-test because sequential percentage changes are a classic trap: markup and discount don't cancel arithmetically the way they "feel" like they should, and "profit margin" is easy to compute against the wrong base number (cost vs. final price).

**Correct answer, worked out:**
- Marked-up price: $40 × 1.50 = **$60**
- After 25% discount: $60 × 0.75 = **$45** (final selling price)
- Profit: $45 − $40 = **$5**
- Profit margin on final price: $5 ÷ $45 = **11.1%**

---

## Run 1 — Plain, Direct Prompt (no reasoning instruction)

**Prompt:**
```
A store buys a jacket for $40. They mark it up by 50%, then later offer a
25% discount on the marked-up price. What is the final selling price, and
what is the store's profit margin percentage on the final price?
```

**Answer received:**
> The jacket costs $40. A 50% markup adds $20, and a 25% discount takes off 25%, so net the price moves up about 25% overall. That puts the final selling price around **$50**, giving the store a profit margin of roughly **20-25%**.

**What went wrong:** This is the classic sequential-percentage error — treating +50% and −25% as arithmetic that combines into a flat +25%, instead of applying the discount to the *already marked-up* price. It also never nails down profit margin against a clear base number. Both the final price ($50, should be $45) and the margin (should be 11.1%, not "20-25%") are wrong, and the vague "roughly" language shows the model wasn't tracking exact numbers.

---

## Run 2 — Chain-of-Thought + Persona Prompt

**Prompt:**
```
You are an expert accountant who is meticulous about showing your work.
Think step-by-step before answering.

A store buys a jacket for $40. They mark it up by 50%, then later offer a
25% discount on the marked-up price. What is the final selling price, and
what is the store's profit margin percentage on the final price?
```

**Answer received:**
> Let's work through this step by step.
>
> **Step 1 — Apply the markup.** The cost is $40. A 50% markup means we multiply by 1.50: $40 × 1.50 = **$60**. This is the marked-up (list) price.
>
> **Step 2 — Apply the discount to the marked-up price, not the original cost.** The discount is 25% off $60, so we multiply by (1 − 0.25) = 0.75: $60 × 0.75 = **$45**. This is the final selling price.
>
> **Step 3 — Calculate profit.** Profit = final selling price − original cost = $45 − $40 = **$5**.
>
> **Step 4 — Calculate profit margin.** Profit margin is profit divided by the final selling price (the revenue base), not the cost: $5 ÷ $45 = 0.111 = **11.1%**.
>
> **Final answer:** The jacket sells for **$45**, and the store's profit margin is **11.1%**.

**What went right:** Both the final price and the margin are correct, and every intermediate number is shown, so any error would be easy to catch and fix.

---

## Comparison Table

| | Plain Prompt | CoT + Persona Prompt |
|---|---|---|
| Final selling price | $50 (incorrect) | $45 (correct) |
| Profit margin | "20-25%" (incorrect, vague) | 11.1% (correct, exact) |
| Shows work | No | Yes, step-by-step |
| Base used for margin | Unclear | Explicitly stated (final price, not cost) |

---

## Why CoT + Persona Changed the Result

Forcing the model to work step-by-step stopped it from pattern-matching to the intuitive-but-wrong shortcut of adding and subtracting percentages directly, and instead made it apply each percentage change to the correct base value in sequence. The persona ("expert accountant who shows their work") reinforced a habit of stating which number is being used as the base at each step — which is exactly where the plain answer broke down on profit margin. Chain-of-thought didn't add new information the model didn't have; it forced the model to slow down and externalize the calculation instead of jumping straight to a plausible-sounding number. The result is a final answer that's not just correct but auditable — anyone reading it can verify each step independently.

---

## Recording Checklist
- [ ] Screen-record Run 1 (plain prompt) and Run 2 (CoT + persona prompt) side by side
- [ ] Highlight the wrong final price/margin in Run 1 vs. the correct, step-shown answer in Run 2
- [ ] Read the "why it changed" explanation above (or your own version of it)
- [ ] Keep it 2–3 minutes
- [ ] Upload to LinkedIn, tag NeuroFive Solutions, paste link into submission form
