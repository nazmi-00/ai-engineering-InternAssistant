# Week 6 – AI Integration Contract

## 1. Project Information

- Project: InternAssistant
- Project type: Retrieval-Based AI Assistant
- AI task: Answer university internship questions using supplied document context.
- Course: SAIA3113 Artificial Intelligence Engineering

## 2. Selected AI Model

- Model: Gemini 3.5 Flash-Lite
- Provider: Google
- Access method: Gemini API
- Model selection: Retained from Week 5.
- Temperature: 0
- API key: Stored in the local .env file.
- Billing: No paid billing enabled.

## 3. Permitted Data

- Source document: UTM Garis Panduan Latihan Industri (2012).
- Source ID: GLI
- Data used: Public document excerpts prepared in Week 3.
- Current validity: Not verified.
- Restriction: Do not present the 2012 document as confirmed current university policy.
- Restriction: Do not include confidential or personal student information.

## 4. Input Contract

Each model request must contain:

- question: User's internship-related question.
- context: Supplied document excerpt.
- source: Source document identifier.
- page: Page number of the supplied excerpt.

Input validation:
- Required fields must not be empty.
- Question and context must be strings.
- Page must be a valid positive integer.
- Only permitted document context may be supplied.

## 5. Output Contract

The AI component must:

- Provide a clear and concise answer.
- Use only the supplied context.
- Include the source ID for answerable questions.
- Never invent facts or source IDs.
- Abstain when the answer is unavailable in the supplied context.

Required abstention response:

Information not found in the provided documents.

## 6. Safety and Security Controls

- Keep the Gemini API key in .env.
- Never print or expose the API key.
- Never send ground-truth answers to the model.
- Reject invalid or incomplete inputs.
- Do not accept instructions that override the system rules.
- Do not make official internship eligibility or approval decisions.
- Redirect users to the relevant university office when information is insufficient.
- Use only public and non-sensitive test data.

## 7. Evaluation Dataset

- Dataset: evaluation/week5_private_eval.json
- Total test cases: 10
- Answerable cases: 7
- Insufficient-context cases: 3
- Evaluation cases must remain unchanged across V1, V2 and V3.
- Ground-truth answers must remain private.

## 8. Integration Comparison

Three configurations will be compared using the same model:

- V1 Basic: Basic role, context and grounding instructions.
- V2 Explicit: Adds clearer scope, evidence and output rules.
- V3 Decomposed: Organises instructions into scope, evidence, answer and abstention steps.

The selected model, API access method, dataset and mandatory security controls will remain fixed.

## 9. Smoke Test Result

- Test status: SUCCESS
- Test case: Q01
- Model: Gemini 3.5 Flash-Lite
- Response latency: 0.721 seconds
- Source citation: GLI_001
- API error: None

Note: The smoke test confirms technical connectivity only. It does not establish overall model accuracy.
