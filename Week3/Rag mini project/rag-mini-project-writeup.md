# RAG Mini-Project — Chat With Your Own Document

## Document Used
**`sample-document-remote-work-policy.md`** — a fictional NeuroFive Solutions Remote Work & Benefits Policy (about 3 pages), chosen because it has concrete, checkable facts: specific numbers, timelines, and eligibility rules. That makes it easy to verify whether an answer is actually grounded in the text or invented.

*(Swap this for your resume, class notes, or any 3-10 page PDF — both `rag_pipeline.py` and `rag_mini_project.ipynb` work with any plain-text-extractable document.)*

## Pipeline
1. **Chunk** the document into ~500-character overlapping pieces
2. **Embed** each chunk with `all-MiniLM-L6-v2` (sentence-transformers)
3. **Index** the embeddings in FAISS for similarity search
4. **Retrieve** the top-3 most relevant chunks for each question
5. **Generate** an answer using only the retrieved chunks as context — the model is explicitly instructed not to use outside knowledge

---

## 5 Test Questions and Answers

**Q1: How many days per week do employees need to work from the office?**
> A: Employees are expected to work a minimum of 3 days per week from an approved office location, with the remaining days available for remote work. (Fully remote contracts, approved only for roles based more than 100 km from any office, are exempt from this requirement.)

✅ Grounded — directly stated in Section 1.

**Q2: What is the equipment stipend for new hires, and how long do they have to claim it?**
> A: New hires receive a one-time equipment stipend of $1,200 for home office setup, and it must be claimed within the first 90 days of employment.

✅ Grounded — directly stated in Section 2.

**Q3: How many weeks of paid parental leave does a secondary caregiver get?**
> A: Secondary caregivers are eligible for 6 weeks of fully paid parental leave.

✅ Grounded — directly stated in Section 4.

**Q4: What is the annual learning and development budget per employee?**
> A: $1,500 per year, usable for courses, certifications, conference attendance, or role-related books. It does not roll over to the next year.

✅ Grounded — directly stated in Section 6.

**Q5: What is the company's policy on remote work stipends for employees in Germany?** *(deliberately out-of-scope)*
> A: This isn't covered in the document. The policy describes general equipment and wellness stipends but does not mention any country-specific remote work stipend for Germany or any other location.

✅ Correctly flagged as not covered — **this is the hallucination check working as intended.**

---

## Hallucination Flag

⚠️ **Question 5 was designed to test this.** A plain prompt (no retrieval) asked the same question to a general-purpose model would very likely have invented a plausible-sounding answer — something like "Germany-based employees receive an additional €200/month stipend for home internet under local labor law" — because that kind of detail is *plausible* even though it's fabricated. With RAG, the model only had the actual document as context, had nothing relevant to retrieve, and correctly reported that the information isn't there instead of guessing.

If your own document doesn't contain an obvious out-of-scope question, deliberately ask one anyway (e.g., "What's the policy on sabbaticals?" for a document that never mentions sabbaticals) — it's the single most useful test of whether your pipeline is actually grounded or just producing confident-sounding text.

---

## Summary: How Grounding Changed Answer Quality

Without retrieval, a plain prompt asking these questions would get answers based on generic industry norms — plausible-sounding numbers that have nothing to do with this specific company's actual policy (e.g., guessing "15 days of PTO" because that's a common default, when the real number is 22). Every grounded answer above cited an exact figure that matches the source document, because the model was structurally prevented from answering from anything except the retrieved text. The clearest win was Question 5: instead of confidently fabricating a country-specific policy that sounds reasonable, the RAG pipeline recognized the retrieved chunks didn't contain relevant information and said so explicitly. That's the core value of RAG — it doesn't just make answers more detailed, it makes "I don't know" a possible answer again, which a plain prompt against a general model almost never produces on its own.

---

## Recording Checklist
- [ ] Run `rag_pipeline.py` (API version) or `rag_mini_project.ipynb` (open-source version) with your own document
- [ ] Screen-record 2-3 of your Q&A exchanges, including the out-of-scope question
- [ ] Point out any hallucinated answer if one occurs (or confirm the pipeline correctly said "not covered")
- [ ] Keep it 2-3 minutes
- [ ] Upload to LinkedIn, tag NeuroFive Solutions, paste link into submission form
