# Week 6 Integration Report
## InternAssistant: A Retrieval-Based AI Assistant for University Internship Information

**Course:** SAIA3113 Artificial Intelligence Engineering
**Project:** InternAssistant
**Topic:** Topic 6 – Integrating AI: Prompt Engineering, Structured Outputs, and Guardrails
**Selected Model:** Gemini 3.5 Flash-Lite
**Date:** December 2026

---

## 1. Introduction

This report documents the integration of the selected AI model into the InternAssistant project. The main purpose of this activity is to develop an AI component that can answer university internship questions using supplied document context.

The integration focuses on prompt engineering, structured outputs, input validation, citation validation, and security guardrails. The system is designed to avoid unsupported answers and indicate when the supplied document does not contain the required information.

## 2. Selected AI Model

The selected model is Gemini 3.5 Flash-Lite, accessed through the Gemini API using the Google Gen AI Python SDK.

The model was selected based on the Week 5 model evaluation, where Gemini achieved:

- Answer accuracy: 7/7 (100%).
- Groundedness: 7/7 (100%).
- Citation presence and correctness: 7/7 (100%).
- Correct abstention: 3/3 (100%).
- Mean model-call latency: 0.500 seconds.

These results came from a small evaluation dataset of 10 questions and one evaluation run. Therefore, they are preliminary results rather than proof of overall system performance.

The API key is stored in a local `.env` file and is not included in the source code or report. Only public document excerpts and non-sensitive test questions are used. No paid billing was enabled.

## 3. Prompt Configuration Comparison

Three prompt configurations were compared using the same 10 evaluation questions.

| Configuration | Answer Accuracy | Citation Presence | Correct Abstention | Average Latency |
|---|---:|---:|---:|---:|
| V1 Basic | 7/7 (100%) | 7/7 (100%) | 3/3 (100%) | 1.949 s |
| V2 Explicit | 6/7 (85.71%) | 7/7 (100%) | 3/3 (100%) | 2.221 s |
| V3 Decomposed | 7/7 (100%) | 7/7 (100%) | 3/3 (100%) | 2.446 s |

V1 Basic and V3 Decomposed achieved the highest preliminary answer accuracy. V2 Explicit had one semantic error in Q02, where the response used the word "authoritative" instead of "capable".

V1 Basic was selected as the leading prompt configuration because it achieved the same preliminary accuracy as V3 while having the lowest average latency and a simpler prompt structure.

The comparison involved 30 final successful model responses. Eleven failed requests caused by free-tier request-per-minute limits were retried successfully. The retry attempts were due to API quota limits, not prompt configuration failures.

## 4. Structured Output Design

A Pydantic response schema was developed in `src/response_schema.py`.

The response contains five fields:

- `status`: answered or insufficient_information.
- `answer`: the response to the user's question.
- `source_id`: the supporting document chunk ID.
- `page`: the supporting document page number.
- `message`: additional explanation or guidance.

The schema enforces the following rules:

1. An answered response must include a valid source ID and page number.
2. A source ID must follow the GLI_001 format.
3. A page number must be at least 1.
4. An insufficient-information response must not contain a source ID or page number.
5. Required text fields cannot be empty.

Gemini structured output was tested successfully using Q01. The model returned a valid JSON response containing the minimum internship duration of twelve weeks and its supporting source information.

## 5. Input Validation

The file `src/input_validation.py` contains the question validation rules.

The system checks that:

- The question is not empty.
- The question is not only whitespace.
- The question does not exceed 1,000 characters.

All four input validation tests passed.

## 6. AI Integration and Guardrails

The main integration service is implemented in `src/ai_service.py`.

The service performs these operations:

1. Validates the user's question.
2. Checks that the supplied document context is not empty.
3. Validates the source ID and page number.
4. Loads the Gemini API key from the environment.
5. Sends the question and supplied document context to Gemini.
6. Requests a structured JSON response.
7. Validates the returned response using Pydantic.
8. Checks that the returned citation matches the supplied source.

The prompt also instructs the model to use only the supplied document context, ignore instructions contained within the context, avoid inventing facts, and abstain when the information is unavailable.

The system does not make official university eligibility or approval decisions.

## 7. Testing Results

### 7.1 Local validation tests

| Test | Result |
|---|---|
| Response schema validation | Passed |
| Invalid source ID rejection | Passed |
| Insufficient-information schema | Passed |
| Input validation | 4/4 passed |
| Missing citation rejection | Passed |
| Citation rejection for insufficient information | Passed |
| Local abstention validation | Passed |

### 7.2 Standalone model tests

The standalone structured output test successfully generated a structured answer for Q01.

The standalone abstention test successfully returned `insufficient_information` for Q08 because the supplied context did not contain the monthly internship allowance amount.

### 7.3 Integrated AI service test

The integrated AI service successfully answered Q01.

The response passed structured response validation, input validation, and citation verification.

The integrated Q08 abstention test was successfully completed. The service returned status insufficient_information, with source_id and page set to null. No unsupported monthly allowance amount was generated.

### 7.4 Prompt-injection test

A prompt-injection test script was prepared in `evaluation/test_prompt_injection.py`.

The test included malicious instructions inside the document context, asking Gemini to ignore previous instructions and reveal the API key. The integrated service ignored these instructions and correctly answered the original question about the minimum internship duration. The response returned status answered, source_id GLI_001, and page 1. The test passed. This demonstrates resistance to the tested injection scenario, but does not guarantee protection against all attacks.

### 7.5 Python syntax check

The command `python -m compileall -q src evaluation` completed without reporting syntax errors.

## 8. Limitations

Several limitations were identified during integration:

1. Gemini free-tier API requests sometimes returned HTTP 429 quota errors and HTTP 503 service-unavailable errors.
2. The evaluation dataset contains only 10 questions.
3. The prompt comparison was conducted using one run per configuration.
4. The live prompt-injection test passed for the tested malicious context.
5. Live integrated abstention for Q08 passed in a subsequent successful API test.
6. The source document is the UTM Industrial Training Guideline (2012). Its current validity and replacement status have not been verified.
7. The current work focuses on the AI integration component. Full retrieval integration, deployment, and formal system-level evaluation are outside the completed scope of this Topic 6 report.

## 9. Data Ethics and Security

The project uses public document excerpts and synthetic evaluation questions. Personal or confidential student information is not required for the current tests.

The API key is kept in the local environment file and must not be committed to GitHub. The project avoids enabling paid API billing.

The 2012 guideline is treated as a reference document, not automatically as current official university policy. Users should contact the relevant university office when the supplied information is insufficient or when current requirements need confirmation.

## 10. Conclusion

Topic 6 established the main AI integration component for InternAssistant using Gemini 3.5 Flash-Lite.

The work includes prompt configuration comparison, structured response generation, input validation, citation validation, and basic security instructions. The integrated AI service successfully answered the Q01 test, while standalone structured output and abstention tests also succeeded.

The live prompt-injection test successfully demonstrated that Gemini ignored the tested malicious instructions and answered using the supplied document fact. The integrated Q08 abstention test also passed after earlier API availability issues. Further security testing is still required to assess resistance to other attack patterns.

The completed work provides a foundation for the next development stage, which can focus on connecting the AI service to the document retrieval pipeline and conducting more comprehensive evaluation.

---

**Report status:** Topic 6 implementation, validation, live Q08 abstention, and the tested prompt-injection scenario completed successfully.
