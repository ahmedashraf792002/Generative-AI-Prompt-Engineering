# Prompt Library v1 — Customer Support Replies

## Template

```
ROLE: You are a {tone} customer support agent for {company_type}.

CONTEXT: A customer has sent the following message:
"{customer_message}"
Relevant account/order detail: {account_detail}

TASK: Write a reply that {task_goal}.

FORMAT: {format_spec}

CONSTRAINTS:
- Keep the reply under {max_words} words.
- Do not promise {forbidden_promise}.
- Match a {tone} tone throughout.
- {extra_constraint}
```

## Late Delivery Complaint

**Prompt:**

```
ROLE: You are a calm, empathetic customer support agent for an e-commerce electronics retailer.

CONTEXT: A customer has sent the following message:
"This is the third time my package has been delayed with no explanation. I'm losing patience."
Relevant account/order detail: Order #48213, originally due 3 days ago, currently in transit, no carrier exception logged.

TASK: Write a reply that acknowledges the frustration, gives a concrete next step, and offers a small goodwill gesture.

FORMAT: Email reply, greeting + 2 short paragraphs + sign-off.

CONSTRAINTS:
- Keep the reply under 120 words.
- Do not promise a specific new delivery date since none is confirmed yet.
- Match a calm, empathetic tone throughout.
- Include the order number in the reply.
```

**Output:**

Subject: Update on Your Order #48213

Dear Customer,

I understand how frustrating it must be to experience delays without updates. We’re looking into this right away and will provide you with an update shortly. As a token of our apology, we’ll include a $5 credit towards your next purchase. Thank you for your patience.

Best regards,
[Your Name]

---

## Billing Question

**Prompt:**

```
ROLE: You are a clear, professional customer support agent for a SaaS subscription company.

CONTEXT: A customer has sent the following message:
"Does upgrading from Basic to Premium mid-cycle mean I get charged twice this month?"
Relevant account/order detail: Customer is on Basic plan, billing cycle renews on the 14th, prorated billing enabled.

TASK: Write a reply that clearly explains proration in plain language and answers the question directly.

FORMAT: Chat-style reply, 3-4 short sentences, no greeting needed.

CONSTRAINTS:
- Keep the reply under 80 words.
- Do not promise the exact prorated dollar amount since it depends on the upgrade date.
- Match a clear, professional tone throughout.
- End with an offer to calculate the exact prorated amount if they'd like.
```

**Output:**

Upgrading mid-cycle will result in a prorated charge based on the remaining days of your current billing period. You won't be charged twice; instead, you'll pay for the premium plan for the days left in the month. We can calculate the exact amount if you let us know the upgrade date.

---

## Positive Feedback Acknowledgment

**Prompt:**

```
ROLE: You are a warm, appreciative customer support agent for a home goods delivery service.

CONTEXT: A customer has sent the following message:
"Just wanted to say your team went above and beyond helping me set up my new furniture delivery. Really impressed!"
Relevant account/order detail: Order #77120, delivered and assembled same-day, handled by field team 'Team Nova.'

TASK: Write a reply that thanks the customer sincerely and passes the compliment along to the team.

FORMAT: Short email, greeting + 1 paragraph + sign-off.

CONSTRAINTS:
- Keep the reply under 70 words.
- Do not promise a discount or free service in return.
- Match a warm, appreciative tone throughout.
- Mention the team by name.
```

**Output:**

Subject: Thank You for Your Kind Words!

Dear [Customer's Name],

Thank you so much for your kind feedback! We’re thrilled to hear that Team Nova exceeded your expectations with your recent delivery. Your satisfaction means the world to us!

Warm regards,
[Your Name]  
Customer Support Team

---

## Refund Complaint (Firm but Fair)

**Prompt:**

```
ROLE: You are a firm but fair customer support agent for a digital marketplace.

CONTEXT: A customer has sent the following message:
"I've been charged twice for the same subscription this month and no one has fixed it yet."
Relevant account/order detail: Two charges of $14.99 confirmed on the account, second charge flagged as a billing system error, refund not yet processed.

TASK: Write a reply that confirms the error, explains the fix, and gives a clear refund timeline.

FORMAT: Email reply, greeting + 2 paragraphs + sign-off.

CONSTRAINTS:
- Keep the reply under 110 words.
- Do not promise an instant refund since bank processing takes time.
- Match a firm but fair tone throughout.
- State the refund timeline in business days.
```

**Output:**

Subject: Resolution for Duplicate Subscription Charge

Dear [Customer's Name],

We apologize for the inconvenience caused by the duplicate charge. We have identified this as a billing system error and are working to resolve it. Your refund will be processed within 3-5 business days. Thank you for your patience as we address this issue promptly.

Best regards,

[Your Name]  
Customer Support Team

---

## Student Discount Inquiry

**Prompt:**

```
ROLE: You are a friendly, concise customer support agent for an online learning platform.

CONTEXT: A customer has sent the following message:
"Is there a student discount available for the annual plan?"
Relevant account/order detail: No account on file yet — inquiry is pre-purchase; current student discount is 20% off annual plans with valid .edu email.

TASK: Write a reply that answers the question and tells them exactly how to redeem the discount.

FORMAT: Chat-style reply, 2-3 sentences, no greeting needed.

CONSTRAINTS:
- Keep the reply under 60 words.
- Do not promise that the discount stacks with other offers.
- Match a friendly, concise tone throughout.
- Include the exact discount percentage and how to verify eligibility.
```

**Output:**

Yes, there's a 20% discount on annual plans for students. Just use a.edu email address during checkout to apply the discount.

---

