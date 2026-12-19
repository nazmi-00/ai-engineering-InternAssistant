
# Week 5: Model Candidate Comparison

**Project:** InternAssistant: A Retrieval-Based AI Assistant for University Internship Information  
**Date:** 19 December 2026  
**Purpose:** Compare model candidates for document-grounded internship question answering.

## 1. Decision Context

InternAssistant aims to answer university internship questions using information retrieved from official documents. The selected model should provide accurate answers, use the supplied context, identify supporting sources, and abstain when the required information is not available.

This comparison uses public excerpts from the UTM Industrial Training Guideline (2012) and a private evaluation dataset containing 10 questions. The dataset contains seven answerable questions and three questions where the requested information is not available in the supplied context.

No real student personal or confidential information was used.

## 2. Candidate Models

| Candidate | Model identity | Access method | Build / Buy / Adopt / Adapt |
|---|---|---|---|
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | Google Gemini API, unpaid tier | Buy / API service |
| Qwen2.5 1.5B Instruct | `qwen2.5:1.5b` | Local Ollama installation | Adopt existing model |
| GPT-5.4 mini | `gpt-5.4-mini-2026-03-17` | OpenAI API | Buy / API service |

Building a model from scratch is not recommended because it requires substantial data, computing resources and development effort. Fine-tuning is also not selected at this stage because prompt design and retrieval-based grounding should be evaluated first.

## 3. Seven-Axis Candidate Comparison

### Candidate A: Gemini 3.5 Flash-Lite

1. **Data privacy and provider handling:** The current unpaid API tier has data-use and human-review considerations. It is suitable only for public or synthetic test information in this project. Confidential student information should not be submitted.
2. **Lineage, transparency and licence:** The model is accessed through Google's API. It is a proprietary hosted service, not an openly licensed model whose weights can be downloaded.
3. **Performance evidence:** In the 10-question mini-evaluation, it achieved 7/7 correct answers, 7/7 grounded answers, 7/7 correct citations and 3/3 correct abstentions.
4. **Required functionality:** It supports text-based question answering through the API. The exact context-window limit was not verified in this comparison.
5. **Control and deployment:** It is accessed through Google's cloud API. The project depends on provider availability and API access.
6. **Cost and total cost of ownership:** The current tests used the unpaid tier. Paid-tier cost for the expected project workload has not been calculated.
7. **Engineering and operational effort:** Python integration was completed successfully. The project requires API connectivity and secure API-key management.

### Candidate B: Qwen2.5 1.5B Instruct

1. **Data privacy and provider handling:** The model runs locally through Ollama. This allows the prompts to be processed on the local machine rather than sent to a hosted model API. Local device and file security still need to be maintained.
2. **Lineage, transparency and licence:** The specific Qwen2.5-1.5B-Instruct model is released under the Apache 2.0 licence. The model card identifies its architecture and capabilities.
3. **Performance evidence:** It achieved 6/7 correct answers, 6/7 grounded answers and 3/3 correct abstentions. However, it did not provide the expected source citation in any of the seven answerable questions.
4. **Required functionality:** It supports text generation and has a 32K context length according to its model documentation.
5. **Control and deployment:** It can run locally through Ollama, providing more control over the inference environment and reducing dependence on external API availability.
6. **Cost and total cost of ownership:** There is no per-token API charge for local inference. Electricity, hardware limitations and maintenance costs were not measured.
7. **Engineering and operational effort:** Ollama is already installed and the model is available locally. However, the laptop's limited memory and hardware resources may affect performance.

### Candidate C: GPT-5.4 mini

1. **Data privacy and provider handling:** OpenAI states that API inputs and outputs are not used to train models by default. Abuse-monitoring logs may retain content for up to 30 days, subject to applicable exceptions and controls.
2. **Lineage, transparency and licence:** It is a proprietary hosted model. The documented snapshot used for this comparison is `gpt-5.4-mini-2026-03-17`.
3. **Performance evidence:** Not Tested. It was not included in the 10-question mini-evaluation.
4. **Required functionality:** Its official model documentation lists a 400,000-token context window and support for structured outputs and function calling.
5. **Control and deployment:** It is accessed through the OpenAI API. The project depends on provider availability and API access.
6. **Cost and total cost of ownership:** Published API pricing is USD 0.75 per million input tokens and USD 4.50 per million output tokens. Actual project cost has not been estimated.
7. **Engineering and operational effort:** A separate API integration and evaluation would be required. This effort has not been measured.

## 4. Hard Constraints and Soft Priorities

### Hard constraints

| ID | Hard constraint | Reason |
|---|---|---|
| HC1 | Must answer using the supplied document context. | Prevent unsupported internship information. |
| HC2 | Must abstain when information is missing. | Avoid inventing requirements or deadlines. |
| HC3 | Must protect confidential student information. | Avoid exposing private information to unsuitable services. |
| HC4 | Must have a traceable model identity and access method. | Support reproducibility and future evaluation. |
| HC5 | Must be practical to run with available hardware and resources. | Keep the project achievable. |

### Soft priorities

| ID | Soft priority | Reason |
|---|---|---|
| SP1 | Low response latency. | Improve the user experience. |
| SP2 | Low operating cost. | Keep the prototype affordable. |
| SP3 | Easy Python integration. | Reduce development complexity. |

## 5. Preliminary Hard-Filter Results

| Candidate | Preliminary result | Explanation |
|---|---|---|
| Gemini 3.5 Flash-Lite | Conditional | Suitable for public and synthetic data testing, but not confidential student information under the current unpaid-tier arrangement. |
| Qwen2.5 1.5B | Conditional | Suitable as a local baseline, but its citation performance needs improvement. |
| GPT-5.4 mini | Not yet determined | Its privacy and documented capabilities are promising, but task performance has not been tested. |

These are preliminary results for the current prototype. They do not establish production readiness.

## 6. Preliminary Decision

Gemini 3.5 Flash-Lite is the preliminary preferred candidate for the current public-document prototype because it achieved the strongest results in the mini-evaluation, including correct answers, grounded responses, source citations and abstention.

Qwen2.5 1.5B will remain a local alternative and comparison baseline. Its local deployment is useful for privacy, but its source-citation behaviour requires improvement.

GPT-5.4 mini remains a potential alternative. It cannot be ranked by task performance because it was not tested.

## 7. Evidence Limitations

The comparison has several limitations:

- The mini-evaluation contains only 10 questions.
- Manual scoring was used to assess answer correctness, groundedness and citation quality.
- Each question was tested in one evaluation run.
- Retrieval performance was not evaluated.
- Full web application response time was not measured.
- GPT-5.4 mini was not tested.
- Realistic monthly operating costs were not calculated.
- The current source guideline dates from 2012, and its present validity has not been verified.

The model-level results must not be presented as proof that the complete InternAssistant system meets its system-level acceptance criteria.

## 8. Official Documentation

1. Google Gemini API documentation: https://ai.google.dev/gemini-api/docs
2. Google Gemini API terms: https://ai.google.dev/gemini-api/terms
3. Qwen2.5-1.5B-Instruct model card: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
4. Qwen2.5 official blog: https://qwenlm.github.io/blog/qwen2.5-llm/
5. OpenAI GPT-5.4 mini model documentation: https://developers.openai.com/api/docs/models/gpt-5.4-mini
6. OpenAI API data controls: https://developers.openai.com/api/docs/guides/your-data
7. OpenAI API pricing: https://developers.openai.com/api/docs/pricing

## 9. Decision Status

**Status:** Preliminary selection for academic prototype testing.

**Preferred candidate:** Gemini 3.5 Flash-Lite, restricted to public and synthetic test information under the current unpaid-tier arrangement.

**Review required:** Reassess the selection if confidential information is introduced, provider terms change, costs become significant, or further system-level evaluation produces different results.
