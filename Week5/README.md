# Customer Feedback Auto-Triage

An AI-powered no-code automation workflow built with **n8n**, **Groq**,
and **Google Sheets** to automatically analyze, summarize, categorize,
and prioritize customer feedback.

## Project Overview

This project demonstrates how AI can be connected to a real business
workflow without building a full custom application.

Whenever a new customer feedback row is added to Google Sheets, the
workflow automatically sends the feedback to a Groq-powered LLM. The AI
analyzes the feedback and generates:

-   A concise summary
-   A category
-   An urgency level

The results are then written back to Google Sheets automatically.

## Objective

The goal of this project is to demonstrate a practical **No-Code AI
Automation** workflow that can reduce repetitive customer-feedback
processing and help teams identify important issues faster.

## Technologies Used

-   **n8n** --- Workflow automation
-   **Groq** --- AI inference
-   **Groq Chat Model** --- LLM used for feedback analysis
-   **Google Sheets** --- Trigger and result storage
-   **Basic LLM Chain** --- AI processing
-   **JavaScript** --- JSON response parsing inside n8n

## Workflow Architecture

``` text
New Google Sheets Row
        |
        v
Basic LLM Chain
        |
        +---- Groq Chat Model
        |
        v
Parse AI Response
        |
        v
Write Results Back to Google Sheets
```

## How It Works

### 1. Trigger

The workflow monitors a Google Sheets document for new customer feedback
rows.

### 2. AI Processing

The feedback is sent to the Groq Chat Model through the Basic LLM Chain.

The AI analyzes the feedback and returns structured JSON containing:

-   `summary`
-   `category`
-   `urgency`

### 3. Response Parsing

The AI response is parsed and converted into structured fields.

### 4. Final Action

The generated results are automatically written back to the
corresponding Google Sheets record.

## AI Classification Categories

The workflow can classify feedback into categories such as:

-   Positive
-   Negative
-   Feature Request
-   Bug Report
-   Complaint
-   Other

Urgency levels:

-   High
-   Medium
-   Low

## AI Prompt

The workflow uses the following prompt:

``` text
You are an AI customer feedback analysis assistant.

Analyze the following customer feedback:

{{ $json.Feedback }}

Return ONLY valid JSON in this exact format:

{
  "summary": "A concise summary of the feedback",
  "category": "Positive|Negative|Feature Request|Bug Report|Complaint|Other",
  "urgency": "High|Medium|Low"
}

Rules:
- Analyze the actual feedback provided.
- Do not say "No feedback provided" if feedback exists.
- summary must be concise and clear.
- category must be exactly one of the provided categories.
- urgency must be exactly High, Medium, or Low.
- Do not include markdown.
- Do not include ```json.
- Return JSON only.
```

## Test Cases

### Test 1 --- Positive Feedback

**Input:**

> I really enjoyed using the application. It is fast, easy to use, and
> the interface is very clear. Great work!

**AI Result:**

-   Category: Positive
-   Urgency: Low
-   Summary: Customer enjoyed using the application due to its speed and
    ease of use.

### Test 2 --- Bug Report

**Input:**

> The application crashes every time I try to upload a PDF file. I have
> tried several times, but the problem still occurs.

**AI Result:**

-   Category: Bug Report
-   Urgency: High
-   Summary: Application crashes when uploading PDF files.

### Test 3 --- Feature Request

**Input:**

> The application is useful, but I would like to see a dark mode option
> and the ability to export the results as an Excel file.

**AI Result:**

-   Category: Feature Request
-   Urgency: Medium
-   Summary: Customer requests dark mode and Excel export features.

### Test 4 --- Complaint

**Input:**

> I was charged twice for the same subscription. Please check my account
> and refund the extra payment.

**Expected AI Result:**

-   Category: Complaint
-   Urgency: High
-   Summary: Customer reports being charged twice and requests a refund.

## Example Output

  Name            Feedback Type         Category          Urgency
  --------------- --------------------- ----------------- ---------
  Ahmed Ashraf    Positive feedback     Positive          Low
  Ahmed Alsayed   PDF upload problem    Bug Report        High
  Sara            New feature request   Feature Request   Medium
  Omar Hassan     Duplicate payment     Complaint         High

## Screenshots

Add the following screenshots to the `screenshots/` folder:

-   `workflow.png` --- Complete n8n workflow
-   `test-results.png` --- AI processing results
-   `google-sheet-results.png` --- Results written back to Google Sheets

## Project Files

``` text
customer-feedback-auto-triage/
│
├── README.md
├── workflow/
│   └── customer-feedback-auto-triage.json
│
├── screenshots/
│   ├── workflow.png
│   ├── test-results.png
│   └── google-sheet-results.png
│
└── .gitignore
```

## Setup

1.  Install or run n8n.
2.  Create a Google Sheets credential in n8n.
3.  Create a Groq API credential in n8n.
4.  Import the workflow JSON.
5.  Connect the Google Sheets trigger to the target spreadsheet.
6.  Select the Groq Chat Model.
7.  Verify the AI prompt and Google Sheets field mappings.
8.  Activate the workflow.
9.  Add new feedback rows to test the automation.

## Security

API keys, OAuth credentials, passwords, and other secrets must **never**
be committed to GitHub.

Use n8n credentials or environment variables for sensitive information.

## Business Value

This automation can help customer-support and operations teams:

-   Process feedback faster
-   Identify urgent issues automatically
-   Categorize customer requests
-   Generate concise summaries
-   Reduce manual spreadsheet processing
-   Create a foundation for more advanced AI-powered workflows

## Future Improvements

Possible improvements include:

-   Automatic email notifications for high-urgency feedback
-   Slack alerts for critical issues
-   Sentiment analysis
-   Automatic response drafting
-   Dashboard visualization
-   Human approval before sending customer responses
-   Integration with CRM systems

## Demo Video

The project demonstration video is published on LinkedIn as part of the
NeuroFive Solutions internship task.

**LinkedIn Demo:** Add your LinkedIn post URL here.

## Internship Task

**Program:** NeuroFive Solutions\
**Track:** Generative AI & Prompt Engineering\
**Task:** Week 5 --- No-Code AI Automation: Connect AI to a Real
Workflow

------------------------------------------------------------------------

## Author

**Ahmed Ashraf**

Generative AI & Prompt Engineering Intern
