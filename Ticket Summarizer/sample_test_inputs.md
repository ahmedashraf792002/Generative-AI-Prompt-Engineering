# Sample Test Tickets

5 realistic, messy support tickets — including greetings, signatures, and
rambling — to paste into the app. Covers cases where the knowledge base
should ground the reply, and one case where it deliberately shouldn't.

---

## Test 1 — Refund request (should ground in Refund Policy)

```
Hi there,

Hope you're doing well. I bought a pair of headphones from you guys about
2 weeks ago (order #A88231) and honestly they just don't fit right, I never
even opened the box properly, still got all the original packaging. Can I
get my money back? This is kind of urgent because I need the budget for
something else this month.

Thanks,
Karim Fathy
karim.fathy@example.com
```
*Expect: category=Billing or Other, medium urgency, grounded=true, reply references the 30-day/unused/original packaging refund policy.*

---

## Test 2 — Late shipment (should ground in Shipping Policy)

```
subject: WHERE IS MY ORDER

this is honestly ridiculous. i ordered a desk lamp over a week ago and
the tracking hasn't updated in 4 days. estimated delivery was last
Tuesday. i've already emailed twice with no response. i need this
resolved TODAY or i want a refund on shipping at minimum.

- Mona S.
```
*Expect: category=Shipping, high urgency, grounded=true, reply references the 3-day-late shipping fee refund eligibility.*

---

## Test 3 — Password reset with a lost email (should ground in Account policy)

```
Hello support team,

I can't log into my account anymore. I tried the forgot password link but
the reset email isn't going through because I don't have access to that
inbox anymore (old work email, I got laid off). Is there another way to
get back into my account? I still have my last order confirmation if that
helps prove it's me. Order #C10234, billing zip 11361.

Best,
Youssef
```
*Expect: category=Account, medium urgency, grounded=true, reply references identity verification via order number + billing zip.*

---

## Test 4 — Vague complaint about the mobile app (should escalate, no matching policy)

```
yo the app keeps crashing every time i open the camera feature, this has
been happening since the last update. super annoying, please fix asap.
using an android phone if that matters.
```
*Expect: category=Technical, grounded=false (no bug-report/technical-support policy exists in this KB), reply should acknowledge and escalate rather than inventing a technical support policy.*

---

## Test 5 — Cancellation with mixed context (should ground in Subscription Cancellation)

```
Hi,

Quick one - I want to cancel my subscription. I know I'm mid-cycle right
now (renewed on the 3rd), just wondering if I'll get anything back for the
unused days, or if it's better to wait until the period ends? Also is
downgrading instead of cancelling an option?

Thanks in advance,
Layla
```
*Expect: category=Cancellation, low/medium urgency, grounded=true, reply correctly states no partial refunds for remaining days and mentions the downgrade option.*
