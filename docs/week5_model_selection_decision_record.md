
# InternAssistant: Week 5 Model Selection Decision Record

**Project:** InternAssistant: A Retrieval-Based AI Assistant for University Internship Information  
**Course:** SAIA3113 Artificial Intelligence Engineering  
**Report:** Week 5 – Model Selection Decision Record (MSDR)  
**Date:** 19 December 2026  
**Decision version:** 1.0  
**Decision status:** Preliminary selection for academic prototype testing

---

## 1. Decision Context and Traceability

### 1.1 Project overview

InternAssistant is a retrieval-based AI assistant designed to help UTM undergraduate students find information about industrial training requirements, application procedures, required documents and university guidelines.

The system is intended to retrieve relevant information from university documents, generate understandable answers and provide supporting source references. When the available documents do not contain the requested information, the assistant should clearly state that the information is unavailable instead of guessing.

The system must not make official internship eligibility or approval decisions.

### 1.2 Requirements and architecture

This model selection decision follows the requirements and architecture established in Topic 2.

Two important requirements are:

- **FR1 – Answer student questions:** The assistant should answer questions about internship requirements, application procedures, documents and guidelines using information from its knowledge base.
- **RAI3 – Transparency and source citation:** The assistant should provide source references that allow students to verify the information. It must not invent citations or supporting evidence.

The planned architecture follows a document-grounded question-answering workflow:

1. Document source and processing.
2. Prepared document knowledge base.
3. User question through the web interface.
4. Scope validation.
5. Relevant information retrieval.
6. Prompt assembly using retrieved context.
7. Language model response generation.
8. Source reference and insufficient-information handling.

The Week 5 decision focuses on selecting the language model. It does not claim that the complete retrieval and web application have already been evaluated.

### 1.3 Topic 4 data quality decision

The Topic 4 Data Quality and Responsible Data Practices Report recorded a **GO WITH CONDITIONS** decision.

The selected source was the UTM *Garis Panduan Latihan Industri* document (2012).

The audited artefacts were:

- Prepared output: `data/pipeline_v1/document/prepared_chunks.json`
- Matching manifest: `data/pipeline_v1/document/pipeline_manifest.json`

The pipeline produced 29 document chunks using PyMuPDF and RecursiveCharacterTextSplitter, with a chunk size of 1,200 characters and an overlap of 100 characters.

All 29 chunks contained text and page metadata. However, section metadata was missing from 12 chunks. The current validity or replacement status of the 2012 guideline was also not verified.

Therefore, the source is suitable for controlled academic prototype testing with limitations. It must not automatically be treated as the latest university policy.

---

## 2. Build / Buy / Adopt / Adapt Position

Four possible approaches were considered.

| Approach | Decision | Justification |
|---|---|---|
| Build | Deferred | Training a new language model requires substantial data, computing resources and development effort. |
| Buy | Selected conditionally | Using an existing hosted model API provides language generation without training a model from scratch. |
| Adopt | Retained as alternative | An existing open-weight model can be used locally through Ollama. |
| Adapt | Deferred | Fine-tuning is not currently justified because prompting and retrieval-based grounding should be improved and evaluated first. |

The preliminary approach is to use Gemini 3.5 Flash-Lite through its API for public-document prototype testing.

Qwen2.5 1.5B Instruct is retained as a local alternative. GPT-5.4 mini is included as a third candidate for comparison but was not tested.

The selected approach follows the principle of using the least complex available solution that satisfies the current project requirements.

---

## 3. Candidate Evidence

Three model candidates were considered.

### 3.1 Gemini 3.5 Flash-Lite

- Model identifier: `gemini-3.5-flash-lite`
- Provider: Google
- Access method: Gemini API through Python.
- Current access: Unpaid API tier.
- Evaluation status: Tested.
- Intended use: Public-document and synthetic-data prototype testing.

The model was successfully integrated into the evaluation script. It completed all ten evaluation questions without execution errors.

The current unpaid-tier data handling terms create privacy limitations. Prompts and responses may be used to improve Google products and may be reviewed by human reviewers. Therefore, confidential or personal student information must not be submitted through the current configuration.

### 3.2 Qwen2.5 1.5B Instruct

- Model identifier: `qwen2.5:1.5b`
- Provider: Qwen.
- Access method: Local Ollama installation.
- Model size: Approximately 1.5 billion parameters.
- Licence: Apache 2.0 for the specific model release.
- Evaluation status: Tested.
- Intended use: Local baseline and alternative.

The model was already installed on the development laptop, so no additional model download was required.

Its local deployment offers greater control over where inference takes place. However, its response quality and source-citation behaviour require further improvement.

### 3.3 GPT-5.4 mini

- Model identifier: `gpt-5.4-mini-2026-03-17`
- Provider: OpenAI.
- Access method: OpenAI API.
- Evaluation status: Not Tested.
- Intended use: Potential future comparison candidate.

The official documentation describes a 400,000-token context window and support for structured outputs and function calling.

Published API pricing at the time of this comparison is USD 0.75 per million input tokens and USD 4.50 per million output tokens.

Its performance on the InternAssistant evaluation questions remains unknown because it was not included in the actual experiment.

---

## 4. Seven-Axis Comparison

The candidates were compared using seven engineering considerations.

| Engineering axis | Gemini 3.5 Flash-Lite | Qwen2.5 1.5B | GPT-5.4 mini |
|---|---|---|---|
| Data privacy | Unpaid-tier data-use and review limitations | Local inference; device security still required | API data not used for training by default; abuse-monitoring retention may apply |
| Lineage and licence | Proprietary hosted model | Apache 2.0 model release | Proprietary hosted model with documented snapshot |
| Performance evidence | 100% answer accuracy on answerable items | 85.71% answer accuracy on answerable items | Not Tested |
| Required functionality | Text question answering through API | Local text generation | Text generation, structured outputs and function calling |
| Control and deployment | Cloud API | Local Ollama deployment | Cloud API |
| Cost and TCO | Unpaid tier used; paid workload cost N.V. | No per-token API fee; electricity and hardware costs N.V. | Published API pricing available; project cost N.V. |
| Engineering effort | Python integration completed | Ollama integration available | Separate API integration and evaluation required |

**N.V. means Not Verified or Not Available from the current evidence.**

### 4.1 Privacy and data handling

Gemini is suitable for the current public and synthetic test data only. Its unpaid-tier data handling conditions make it unsuitable for confidential student information.

Qwen provides local inference through Ollama. This reduces dependence on an external model provider for processing prompts, although local device security and file protection remain necessary.

OpenAI documents that API inputs and outputs are not used to train models by default. However, abuse-monitoring retention may apply. Zero Data Retention has not been assumed for this project.

### 4.2 Performance and functionality

Gemini achieved stronger results than Qwen in the actual mini-evaluation, particularly in citation presence and correctness.

Qwen successfully answered most questions and correctly abstained when information was missing. However, it did not provide source IDs in its answers to the answerable questions.

GPT-5.4 mini has documented functionality that may be useful for future development, but its task-specific performance is unknown.

### 4.3 Cost and operational effort

Gemini's current tests used the unpaid tier. Its future paid usage cost has not been calculated.

Qwen does not require a per-token API payment when running locally, but it uses the laptop's computing resources. Its electricity and maintenance costs were not measured.

GPT-5.4 mini has published token-based pricing, but its actual project cost depends on input size, output size and usage frequency.

---

## 5. Hard-Filter Results

Five hard constraints were applied.

| ID | Hard constraint | Verification |
|---|---|---|
| HC1 | The model must support document-grounded question answering. | Tested using supplied document context. |
| HC2 | The model must abstain when information is unavailable. | Tested using three insufficient-context questions. |
| HC3 | Confidential student information must not be sent to an unsuitable service. | Checked against deployment and provider data-handling conditions. |
| HC4 | Model identity and access method must be traceable. | Model identifiers and access methods recorded. |
| HC5 | The approach must be practical with available development resources. | Existing local model and API integrations considered. |

### 5.1 Candidate eligibility

| Candidate | Hard-filter decision | Reason |
|---|---|---|
| Gemini 3.5 Flash-Lite | Conditional pass | Suitable for public and synthetic information, but not confidential student data under the current unpaid-tier arrangement. |
| Qwen2.5 1.5B | Conditional pass | Practical local alternative, but source-citation performance needs improvement. |
| GPT-5.4 mini | Unresolved | Documented capabilities are available, but task performance has not been tested. |

### 5.2 Soft priorities

The following priorities were also considered:

- **SP1 – Low response latency:** Prefer faster responses while maintaining acceptable answer quality.
- **SP2 – Low operating cost:** Prefer a solution that is affordable for an academic prototype.
- **SP3 – Easy integration:** Prefer a model that can be integrated into the existing Python development environment.

Gemini performed well in the observed response latency and quality measurements. Qwen offers local deployment but has weaker citation performance.

---

## 6. Private Mini Evaluation

### 6.1 Evaluation objective

A controlled mini-evaluation was conducted to compare Gemini 3.5 Flash-Lite and Qwen2.5 1.5B using the same ten questions.

The evaluation focused on:

1. Answer correctness.
2. Groundedness in supplied document context.
3. Citation presence.
4. Citation correctness.
5. Correct abstention.
6. Response latency.
7. Execution errors.

### 6.2 Evaluation dataset

The private evaluation dataset contains ten questions:

| Question category | Number |
|---|---:|
| Answerable questions | 7 |
| Insufficient-context questions | 3 |
| Total | 10 |

The questions cover internship duration, purpose, objectives, registration conditions, course registration restrictions, placement changes and overseas industrial training.

Three questions intentionally request information that is not available in their supplied context. These test whether the model can avoid unsupported answers.

The evaluation dataset is stored locally at:

`evaluation/week5_private_eval.json`

It is excluded from GitHub because it is a private evaluation artefact.

### 6.3 Evaluation conditions

Both models were tested using:

- The same ten questions.
- The same supplied document context for each question.
- The same prompt structure.
- Temperature set to 0.
- The same Python evaluation script.
- One evaluation run per question and model.

The script recorded model responses, execution errors and elapsed time.

Manual scoring was used to assess answer correctness, groundedness, citation presence, citation correctness and abstention.

### 6.4 Actual evaluation results

| Metric | Gemini 3.5 Flash-Lite | Qwen2.5 1.5B |
|---|---:|---:|
| Answer accuracy | 7/7 (100%) | 6/7 (85.71%) |
| Groundedness | 7/7 (100%) | 6/7 (85.71%) |
| Citation presence | 7/7 (100%) | 0/7 (0%) |
| Citation correctness | 7/7 (100%) | 0/7 (0%) |
| Correct abstention | 3/3 (100%) | 3/3 (100%) |
| Average latency | 0.500 seconds | 3.342 seconds |
| Execution errors | 0 | 0 |

Answer accuracy and groundedness are calculated over the seven answerable questions. Citation metrics also use the seven answerable questions. Correct abstention uses the three insufficient-context questions.

Average latency is calculated across all ten questions for each model.

### 6.5 Failure analysis

Gemini answered all seven answerable questions correctly and included the correct source IDs. It also correctly stated that information was not found for all three insufficient-context questions.

Qwen answered six of the seven answerable questions correctly. Its main answer-quality issue occurred in the question about internship registration conditions. The response incorrectly implied that multiple conditions had to be satisfied together, changing the meaning of the original guideline.

Qwen also failed to provide explicit source IDs in its seven answerable responses. Although some responses contained relevant information from the supplied context, they did not meet the citation requirement.

Both models correctly abstained on all three insufficient-context questions.

### 6.6 Latency observations

Gemini achieved an average observed latency of approximately 0.500 seconds.

Qwen achieved an average observed latency of approximately 3.342 seconds. Its first request took longer than the remaining requests, possibly due to model loading or warm-up. This explanation is an inference and has not been independently verified.

These measurements represent model-call evaluation latency, not complete web application response time.

### 6.7 Evaluation limitations

The experiment has several limitations:

- Only ten questions were evaluated.
- Each question was tested once per model.
- Manual scoring may introduce judgement differences.
- GPT-5.4 mini was not tested.
- No repeated trials were performed.
- Realistic monthly API and infrastructure costs were not measured.
- Retrieval performance was not evaluated.
- Full web application response time was not measured.

Therefore, these results are preliminary model-level evidence. They do not demonstrate that the complete InternAssistant system meets its acceptance criteria.

---

## 7. Selected Model and Trade-offs

### 7.1 Preliminary selection

**Gemini 3.5 Flash-Lite is selected provisionally for the current public-document academic prototype.**

The decision is based on the actual mini-evaluation results. Gemini achieved 100% answer accuracy, 100% groundedness, 100% citation presence, 100% citation correctness and 100% correct abstention in the tested questions.

It also recorded a lower average model-call latency than Qwen in this experiment.

### 7.2 Trade-offs

The main trade-off is between model performance and data governance.

Gemini provides stronger measured answer and citation performance, but the current unpaid-tier data handling conditions restrict its use to public and synthetic information.

Qwen provides a local alternative with greater control over the inference environment. However, its citation behaviour and one answer interpretation need improvement.

GPT-5.4 mini remains a possible future candidate, but there is insufficient experimental evidence to select it.

The selection is not a permanent decision and does not establish production readiness.

---

## 8. Adaptation / Intervention Decision

Fine-tuning is not recommended at this stage.

The evaluation indicates that the main areas for future improvement are document grounding, source citation and accurate interpretation of conditions in the original guideline.

The following interventions are recommended:

1. **Prompt improvement:** Clearly instruct the model to answer only from supplied evidence and abstain when information is insufficient.
2. **Retrieval integration:** Retrieve relevant document chunks before generating an answer.
3. **Source citation:** Pass document IDs and page metadata to the model and validate the returned references.
4. **Answer validation:** Check whether the generated answer is supported by the retrieved text.
5. **Document quality improvement:** Review missing section metadata and verify the current validity of source documents.

Retrieval-augmented generation (RAG) is the preferred next development step because the project is designed around university document evidence.

Fine-tuning or parameter-efficient fine-tuning may be reconsidered only if a clear performance gap remains after prompt and retrieval improvements, and suitable governed training examples become available.

---

## 9. Revisit / Swap Triggers

The current decision must be reviewed when important project conditions change.

| Trigger | Required action |
|---|---|
| Confidential or personal student data is introduced | Reassess provider data handling and use an approved processing environment before testing. |
| Gemini's unpaid-tier terms or access conditions change | Review privacy suitability and API availability. |
| Citation correctness falls below the project target | Improve retrieval, citation validation and prompting; repeat evaluation. |
| Answer accuracy falls below the project target | Investigate incorrect responses and compare alternative models. |
| API cost becomes too high | Estimate total usage cost and reconsider local alternatives. |
| Local model performance becomes acceptable after improvements | Repeat the comparison between local and hosted models. |
| GPT-5.4 mini becomes available for testing | Evaluate it using the same private question set and conditions. |
| The 2012 guideline is found to be outdated or replaced | Update the knowledge base and repeat relevant evaluation. |

The project-level evaluation targets remain:

- **EC1:** Answer accuracy of at least 80%.
- **EC2:** Groundedness of at least 90%, citation presence of 100% and citation-source match of at least 90%.
- **EC3:** Retrieval Precision@5 of at least 70%.
- **EC4:** Out-of-scope handling of at least 90% (13 out of 14 questions).
- **EC5:** 90th-percentile complete system response time below five seconds.

These targets have not been established as achieved by the current model-only mini-evaluation. They require further system-level testing.

---

## 10. Decision Version

| Item | Record |
|---|---|
| Project | InternAssistant |
| Decision record version | 1.0 |
| Decision date | 19 December 2026 |
| Preferred candidate | Gemini 3.5 Flash-Lite |
| Model identifier | `gemini-3.5-flash-lite` |
| Access method | Google Gemini API, unpaid tier |
| Comparison candidate | Qwen2.5 1.5B Instruct |
| Local model identifier | `qwen2.5:1.5b` |
| Third candidate | GPT-5.4 mini |
| GPT model snapshot | `gpt-5.4-mini-2026-03-17` |
| Evaluation dataset | `evaluation/week5_private_eval.json` |
| Evaluation script | `evaluation/week5_model_evaluation.py` |
| Raw results | `evaluation/week5_results/week5_raw_model_results.json` |
| Manual scoring | `evaluation/week5_results/week5_manual_scoring.csv` |
| Decision status | Preliminary selection for public-document prototype testing |

### Final decision statement

Gemini 3.5 Flash-Lite is provisionally selected for the InternAssistant academic prototype because it achieved the strongest results in the controlled ten-question mini-evaluation.

Its use is restricted to public and synthetic information under the current unpaid-tier arrangement. Qwen2.5 1.5B remains a local alternative, while GPT-5.4 mini requires further testing before it can be considered.

The next development stage should focus on retrieval integration, source citation validation and complete system evaluation. The model selection decision must be reviewed when new performance, privacy, cost or data-source evidence becomes available.

---

## References

1. Google AI for Developers. Gemini API Documentation. https://ai.google.dev/gemini-api/docs
2. Google AI for Developers. Gemini API Terms. https://ai.google.dev/gemini-api/terms
3. Qwen. Qwen2.5-1.5B-Instruct Model Card. https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
4. Qwen. Qwen2.5 Official Blog. https://qwenlm.github.io/blog/qwen2.5-llm/
5. OpenAI. GPT-5.4 mini Model Documentation. https://developers.openai.com/api/docs/models/gpt-5.4-mini
6. OpenAI. API Data Controls. https://developers.openai.com/api/docs/guides/your-data
7. OpenAI. API Pricing. https://developers.openai.com/api/docs/pricing
8. UTM. Garis Panduan Latihan Industri (2012). Source document used in the InternAssistant data pipeline.
9. InternAssistant. Week 4 Data Quality and Responsible Data Practices Report.
10. InternAssistant. Week 5 Candidate Comparison and Mini-Evaluation Artefacts.
