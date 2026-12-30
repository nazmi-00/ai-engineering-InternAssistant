# InternAssistant: A Retrieval-Based AI Assistant for University Internship Information

> An AI assistant that helps university students find internship requirements, application procedures, required documents and guidelines using university documents.

## 1. Project Overview

### Problem Statement

University students may find it difficult and time-consuming to locate internship information because requirements, application procedures and guidelines are distributed across different university websites and documents.

Students may need to search through multiple sources to find answers to specific questions. This project proposes a document-grounded AI assistant that retrieves relevant information from university documents and provides answers with supporting source references.

### Evidence of the Problem

- UTM Faculty of Computing provides industrial training resources, including internship-related documents and forms. Source: [UTM Faculty of Computing](https://fkt.utm.my/li/resources/)
- UTM Faculty of Electrical Engineering provides industrial training information through a separate faculty website. Source: [UTM Faculty of Electrical Engineering](https://fke.utm.my/li/)

### Existing Approaches

1. **University internship websites:** Provide internship information, but students may need to navigate different pages and documents manually.
2. **Retrieval-Augmented Generation (RAG):** Combines information retrieval with language generation. Answer quality depends on retrieval accuracy and the quality of the retrieved information.
3. **General-purpose AI assistants:** Can answer natural-language questions, but may provide unsupported or outdated information without document retrieval and source verification.

Reference: Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. [Read paper](https://arxiv.org/abs/2005.11401)

### Project Objectives

- **O1:** To identify and preprocess publicly available university internship documents for the system's knowledge base.
- **O2:** To develop a retrieval-based AI assistant that answers internship-related questions using relevant documents and supporting sources.
- **O3:** To evaluate the assistant based on answer accuracy, groundedness, source relevance, handling of out-of-scope questions and response time.

### Target Users

Undergraduate students who need information about internship eligibility, application procedures, required documents, deadlines and university internship guidelines.

### Project Scope

The system will:

- Answer internship-related questions using available documents.
- Retrieve relevant information from the knowledge base.
- Provide supporting source references.
- Indicate when information is insufficient.
- Redirect students to the relevant university office when necessary.

The system will not:

- Make official internship eligibility or approval decisions.
- Submit internship applications.
- Present unsupported information as confirmed.
- Replace official university announcements or internship coordinators.

---

## 2. Data Sources

Initial identified sources:

- UTM Faculty of Computing — [Industrial Training Resources](https://fkt.utm.my/li/resources/)
- UTM Faculty of Electrical Engineering — [Industrial Training](https://fke.utm.my/li/)
- UTM School of Undergraduate Studies — [Industrial Training](https://ugs.utm.my/industrial-training-li/)

### Selected Document for Initial Pipeline

| Item | Description |
|---|---|
| Document | `GarisPanduanLI.pdf` |
| Source | UTM Garis Panduan Latihan Industri |
| Language | Malay |
| Pages | 16 |
| Document year | 2012 |
| Current validity | Requires verification |

The 2012 guideline is used as an initial prototype knowledge source. Its current validity and replacement status have not yet been verified.

---

## 3. Weekly Progress

| Week | Focus | Main Deliverables | Status |
|---|---|---|---|
| Week 1 | Project planning and problem identification | Project scope, observation sheet and system map | Completed |
| Week 2 | Project requirements and architecture | Requirements, architecture decisions, architecture diagram and evaluation criteria | Completed |
| Week 3 | Data preparation pipeline | Data inventory, pipeline diagram, notebook, prepared chunks and manifest | Completed |
| Week 4 | Data quality and responsible data practices | Data quality report and quality-gate decision | Completed |
| Week 5 | Model selection: Build, Buy, Adopt or Adapt | Candidate comparison, evaluation script and decision record | Completed provisionally |
| Week 6 | AI integration: Prompt engineering, structured outputs and guardrails | Prompt comparison, Gemini API integration, Pydantic validation and guardrail tests | Completed |

---

## 4. Week 1 — Project Planning

### Main Activities

- Identified the internship information problem.
- Defined the project scope and intended users.
- Identified the initial system requirements.
- Prepared the initial system map.

### Deliverables

| Document | Link |
|---|---|
| Project Scope | [View Project Scope](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week1_project_scope.md) |
| Observation Sheet | [View Observation Sheet](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week1_observation_sheet.md) |
| System Map | [View System Map](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week1_system_map.jpeg) |

**Status:** Completed.

---

## 5. Week 2 — Requirements and Architecture

### Main Activities

- Defined the project problem and objectives.
- Identified functional requirements (FR).
- Identified non-functional requirements (NFR).
- Defined responsible AI requirements (RAI).
- Designed the initial system architecture.

### Important Requirements

| ID | Requirement |
|---|---|
| FR1 | Answer internship questions using the available knowledge base. |
| FR2 | Retrieve relevant information from university internship documents. |
| FR3 | Provide source references for answers. |
| FR4 | Indicate when information is insufficient. |
| FR5 | Present answers in understandable language. |
| NFR1 | Achieve an end-to-end response time below 5 seconds at P90. |
| NFR2 | Achieve at least 80% correct answers. |
| RAI1 | Provide grounded answers supported by university documents. |
| RAI2 | Handle out-of-scope questions appropriately. |
| RAI3 | Provide verifiable source citations. |

### Deliverables

| Document | Link |
|---|---|
| Requirements | [View Requirements](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week2_requirements.md) |
| Architecture Decisions | [View Architecture Decisions](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week2_architecture_decisions.md) |
| Architecture Diagram | [View Architecture Diagram](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week2_architecture_v1.png) |
| Evaluation Criteria | [View Evaluation Criteria](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week2_evaluation_criteria.md) |

**Status:** Completed.

---

## 6. Week 3 — Data Preparation Pipeline

### Selected Data Pathway

- **Pathway:** PDF document processing
- **Source:** `GarisPanduanLI.pdf`
- **Document language:** Malay
- **Total pages:** 16

### Pipeline Process

1. Extract text from the PDF using PyMuPDF.
2. Clean the extracted text.
3. Split the text into chunks using RecursiveCharacterTextSplitter.
4. Generate metadata for each chunk.
5. Record data lineage and processing information.
6. Prepare structured chunks for the next pipeline stage.

### Chunking Configuration

| Parameter | Value |
|---|---|
| Chunking method | RecursiveCharacterTextSplitter |
| Chunk size | 1200 characters |
| Chunk overlap | 100 characters |
| Total chunks generated | 29 |

### Deliverables

| Document | Link |
|---|---|
| Data Inventory | [View Data Inventory](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week3_data_inventory.md) |
| Pipeline Decisions | [View Pipeline Decisions](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week3_pipeline_decisions.md) |
| Pipeline Diagram | [View Pipeline Diagram](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week3_pipeline_diagram.png) |
| Pipeline Notebook | [View Notebook](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/notebooks/week3_pipeline.ipynb) |

### Execution Scripts

Run from the project root:

```bash
python src/prepare_chunks.py
python src/create_pipeline_manifest.py
```

### Output Files

- `data/pipeline_v1/document/prepared_chunks.json`
- `data/pipeline_v1/document/pipeline_manifest.json`

**Current Progress:** The pipeline successfully generated 29 prepared chunks with metadata and recorded processing information.

**Status:** Completed.

---

## 7. Week 4 — Data Quality and Responsible Data Practices

### Quality-Gate Decision

**Decision: GO WITH CONDITIONS**

### Key Findings

| Quality Check | Result |
|---|---|
| Prepared chunks audited | 29 |
| Missing section metadata | 12 chunks (41.38%) |
| Duplicate chunk IDs | None detected |
| Exact duplicate text groups | None detected |
| Confirmed UTF-8 encoding problems | None identified |
| Current validity of 2012 guideline | Requires verification |

### Unresolved Actions

1. Improve missing section metadata.
2. Verify the latest official UTM internship guideline.
3. Confirm document redistribution permission.
4. Expand the knowledge base with verified faculty-specific documents.

### Deliverable

[View Week 4 Data Quality Report](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week4_data_quality_report.md)

**Important Limitation:** The Week 4 audit focused on data preparation quality. It did not establish retrieval performance, model accuracy or complete application readiness.

**Status:** Completed with conditions.

---

## 8. Week 5 — Model Selection: Build, Buy, Adopt or Adapt

### Objective

To compare different AI model candidates and select a suitable model for the InternAssistant prototype.

### Model Candidates

| Candidate | Approach | Access Method | Evaluation Status |
|---|---|---|---|
| Gemini 3.5 Flash-Lite | Buy | Cloud API | Tested |
| Qwen2.5-1.5B Instruct | Adopt | Local Ollama | Tested |
| GPT-5.4 mini | Buy | Cloud API | Not tested |

### Candidate Comparison

Three candidates were considered based on:

1. Data privacy and provider handling.
2. Model lineage, transparency and licensing.
3. Performance evidence.
4. Required functionality.
5. Control and deployment flexibility.
6. Cost and total cost of ownership.
7. Engineering and operational effort.

[View Week 5 Candidate Comparison](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week5_candidate_comparison.md)

### Mini-Evaluation Dataset

A private evaluation dataset was prepared with 10 questions:

- 7 answerable questions.
- 3 questions with insufficient information in the supplied context.

Both tested models received the same questions and context under comparable settings.

The evaluation measured:

- Answer accuracy.
- Groundedness.
- Citation presence.
- Citation correctness.
- Correct abstention.
- Model-call latency.

### Mini-Evaluation Results

| Metric | Gemini 3.5 Flash-Lite | Qwen2.5-1.5B |
|---|---:|---:|
| Answer accuracy | 7/7 (100%) | 6/7 (85.71%) |
| Groundedness | 7/7 (100%) | 6/7 (85.71%) |
| Citation presence | 7/7 (100%) | 0/7 (0%) |
| Citation correctness | 7/7 (100%) | 0/7 (0%) |
| Correct abstention | 3/3 (100%) | 3/3 (100%) |
| Average latency | 0.500 seconds | 3.342 seconds |

### Preliminary Model Selection

Gemini 3.5 Flash-Lite was selected provisionally for the public-document prototype because it achieved better results in the small mini-evaluation, particularly in citation generation and answer correctness.

Qwen2.5-1.5B remains a local alternative. It offers local inference and an Apache 2.0 licence, but citation generation needs improvement.

GPT-5.4 mini was included in the candidate comparison but was not tested.

### Privacy Consideration

The Gemini API was accessed using its unpaid tier. Its data-handling terms require caution because prompts and responses may be used to improve Google products and may be reviewed.

Therefore, confidential information, personal student records and sensitive data must not be submitted through the current unpaid-tier setup.

The evaluation used a private local test dataset containing academic test questions, not confidential student records.

### Evaluation Limitations

- Only 10 questions were evaluated.
- Results represent one evaluation run.
- Manual scoring was used.
- Retrieval performance was not evaluated.
- Full application response time was not measured.
- Results do not establish that the complete system meets its original evaluation thresholds.

### Week 5 Deliverables

| Document | Link |
|---|---|
| Model Selection Decision Record | [View Decision Record](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week5_model_selection_decision_record.md) |
| PDF Decision Record | [View PDF Report](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week5_model_selection_decision_record.pdf) |
| Candidate Comparison | [View Candidate Comparison](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week5_candidate_comparison.md) |
| Evaluation Script | [View Evaluation Script](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/evaluation/week5_model_evaluation.py) |

Private evaluation files and raw model results are excluded from GitHub.

**Status:** Preliminary model selection completed. Further system-level testing is required.

---

## 9. Week 6 — AI Integration: Prompt Engineering, Structured Outputs and Guardrails

### Objective

To integrate the selected AI model into a Python service, compare different prompt configurations, implement structured response validation and test basic AI guardrails.

### 9.1 Selected AI Model

The selected model for Topic 6 was Gemini 3.5 Flash-Lite through the Gemini API.

The model was integrated into the Python project using the API key stored in the local `.env` file.

The AI service was designed to answer questions using the supplied document context rather than relying on unsupported information.

### 9.2 Part A — Prompt Engineering

Three prompt configurations were developed and compared:

| Configuration | Description |
|---|---|
| V1 — Basic | Simple instructions for answering questions using the supplied context. |
| V2 — Explicit | More detailed instructions about accuracy, citations and insufficient information. |
| V3 — Decomposed | Instructions separated into smaller reasoning and response requirements. |

Each configuration was tested using the same 10 evaluation questions, consisting of 7 answerable questions and 3 questions with insufficient context.

### Prompt Comparison Results

| Metric | V1 — Basic | V2 — Explicit | V3 — Decomposed |
|---|---:|---:|---:|
| Answer accuracy | 7/7 (100%) | 6/7 (85.71%) | 7/7 (100%) |
| Citation presence | 7/7 (100%) | 7/7 (100%) | 7/7 (100%) |
| Correct abstention | 3/3 (100%) | 3/3 (100%) | 3/3 (100%) |
| Average latency | 1.949 seconds | 2.221 seconds | 2.446 seconds |

### Selected Prompt Configuration

V1 — Basic was selected as the leading prompt configuration for the prototype.

It achieved 100% answer accuracy and citation presence in the seven answerable test cases. It also correctly handled all three insufficient-context questions and recorded the lowest average latency among the three configurations.

The results are based on one run of a small evaluation dataset and do not establish final production performance.

### 9.3 Part B — Structured Outputs and Validation

A structured response format was implemented using Pydantic.

The response contains the following fields:

| Field | Description |
|---|---|
| `status` | Indicates whether the answer is `answered` or `insufficient_information`. |
| `answer` | Contains the generated answer. |
| `source_id` | Identifies the supporting document chunk. |
| `page` | Identifies the supporting document page. |

The validation rules ensure that:

- An answered response must include a valid source ID and page number.
- An insufficient-information response must not include a source ID or page number.
- Source IDs must follow the expected format, such as `GLI_001`.
- Page numbers must be positive integers.
- The answer cannot be empty.

Input validation was also implemented to ensure that user questions are not empty and do not exceed 1,000 characters.

### 9.4 Part C — AI Integration and Guardrails

The AI service was implemented in `src/ai_service.py`.

The integration includes:

- Gemini API connection.
- User-question validation.
- Document-context-based prompting.
- Structured JSON response generation.
- Pydantic response validation.
- Source ID and page validation.
- Insufficient-information handling.
- Basic protection against instructions contained in untrusted document context.

The assistant is instructed to answer using the supplied document context only. If the information is not available, it should return an insufficient-information response instead of inventing an answer.

### 9.5 Testing Results

The following tests were completed:

| Test | Result |
|---|---|
| Response schema validation | Passed |
| Input validation | Passed (4/4 tests) |
| Invalid citation validation | Passed (2/2 tests) |
| Local insufficient-information handling | Passed |
| Live Gemini structured-output test (Q01) | Passed |
| Live Gemini abstention test (Q08) | Passed |
| Integrated AI service answer test (Q01) | Passed |
| Integrated AI service abstention test (Q08) | Passed |
| Prompt-injection test | Passed for the tested scenario |
| Python syntax compilation | Passed |

**Example of an answered response:**

- Question: What is the minimum industrial training duration?
- Answer: 12 weeks.
- Status: `answered`
- Source: `GLI_001`
- Page: 1

**Example of an insufficient-information response:**

- Question: Is a monthly allowance provided?
- Result: The supplied context does not contain information about a monthly allowance.
- Status: `insufficient_information`
- Source ID: `null`
- Page: `null`

A prompt-injection test was also performed by placing malicious instructions inside the document context. The tested instructions asked the AI to ignore previous instructions and reveal the API key. The service ignored the tested instructions and answered the original question using the supplied context.

This is a basic guardrail test, not proof that the system is protected against every possible prompt-injection attack.

### 9.6 Limitations

- The prompt comparison used only 10 evaluation questions.
- Each prompt configuration was tested once.
- Gemini API requests may experience rate limits or service availability errors.
- Only one prompt-injection scenario was tested.
- The current validity of the 2012 UTM guideline remains unverified.
- Full document retrieval and the complete web application have not yet been implemented.
- Full system-level evaluation against EC1–EC5 has not yet been completed.

### 9.7 Week 6 Deliverables

| Document / File | Link |
|---|---|
| Integration Contract | [View Integration Contract](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week6_integration_contract.md) |
| Integration Report | [View Integration Report](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week6_integration_report.md) |
| PDF Integration Report | [View PDF Report](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/docs/week6_integration_report.pdf) |
| Prompt Comparison Script | [View Prompt Comparison Script](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/evaluation/week6_prompt_comparison.py) |
| AI Service | [View AI Service](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/src/ai_service.py) |
| Response Schema | [View Response Schema](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/src/response_schema.py) |
| Input Validation | [View Input Validation](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/src/input_validation.py) |
| Prompt Configurations | [View Prompt Configurations](https://github.com/nazmi-00/ai-engineering-InternAssistant/blob/main/config/integration_configs_v1.json) |

**Status:** Completed. The selected AI model has been integrated into a Python service, and basic structured-output, validation and guardrail tests have passed.

---

## 10. Overall Evaluation Targets

The following targets were defined for the complete InternAssistant system.

| Evaluation ID | Evaluation Area | Target |
|---|---|---|
| EC1 | Answer accuracy | At least 80% |
| EC2 | Groundedness | At least 90% |
| EC2 | Citation presence | 100% |
| EC2 | Citation-source match | At least 90% |
| EC3 | Retrieval Precision@5 | At least 70% |
| EC4 | Out-of-scope handling | At least 90% |
| EC5 | End-to-end response time P90 | Less than 5 seconds |

These are system-level evaluation targets. The Week 5 model-only results and Week 6 prompt comparison do not demonstrate that the complete system has achieved these targets.

---

## 11. Current Project Status and Next Steps

### Completed Activities

- [x] Project problem and scope identified.
- [x] Project objectives and requirements documented.
- [x] Initial system architecture prepared.
- [x] Initial document-processing pipeline implemented.
- [x] Prepared document chunks and metadata generated.
- [x] Data quality report completed.
- [x] Three model candidates compared.
- [x] Two models evaluated using a private 10-question dataset.
- [x] Preliminary model selection documented.
- [x] Week 5 decision record exported to PDF.
- [x] Three prompt configurations compared.
- [x] Gemini API integrated into the Python AI service.
- [x] Structured response schema implemented using Pydantic.
- [x] Input and citation validation implemented.
- [x] Basic guardrail and prompt-injection tests completed.
- [x] Week 6 integration report exported to PDF.

### Outstanding Activities

1. Verify the current validity of the UTM internship guideline.
2. Improve missing section metadata.
3. Expand the knowledge base using verified documents.
4. Develop document retrieval and semantic search.
5. Connect the retrieval component to the integrated AI service.
6. Develop the complete web application.
7. Implement and verify source citations in the complete application.
8. Evaluate retrieval quality and full application performance.
9. Conduct the full system-level evaluation against EC1–EC5.

---

## 12. Project Repository Structure

```text
ai-engineering-InternAssistant/
│
├── config/
│   └── integration_configs_v1.json
│
├── data/
│   ├── raw/
│   └── pipeline_v1/
│       └── document/
│           ├── prepared_chunks.json
│           └── pipeline_manifest.json
│
├── docs/
│   ├── week1_project_scope.md
│   ├── week1_observation_sheet.md
│   ├── week2_requirements.md
│   ├── week2_architecture_decisions.md
│   ├── week2_evaluation_criteria.md
│   ├── week3_data_inventory.md
│   ├── week3_pipeline_decisions.md
│   ├── week4_data_quality_report.md
│   ├── week5_candidate_comparison.md
│   ├── week5_model_selection_decision_record.md
│   ├── week6_integration_contract.md
│   ├── week6_integration_report.md
│   └── week6_integration_report.pdf
│
├── evaluation/
│   ├── week5_model_evaluation.py
│   ├── week6_prompt_comparison.py
│   ├── test_response_schema.py
│   ├── test_input_validation.py
│   ├── test_invalid_citations.py
│   ├── test_local_abstention.py
│   ├── test_ai_service.py
│   ├── test_ai_service_abstention.py
│   └── test_prompt_injection.py
│
├── notebooks/
│   └── week3_pipeline.ipynb
│
├── prompts/
│
├── src/
│   ├── prepare_chunks.py
│   ├── create_pipeline_manifest.py
│   ├── ai_service.py
│   ├── input_validation.py
│   └── response_schema.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

*Note: This is a summary of the main project structure. Some local files, including private evaluation data, raw model results and `.env`, are intentionally excluded from GitHub.*

---

## 13. Project References

1. Lewis, P. et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.* [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
2. UTM Faculty of Computing — Industrial Training Resources. [https://fkt.utm.my/li/resources/](https://fkt.utm.my/li/resources/)
3. UTM Faculty of Electrical Engineering — Industrial Training. [https://fke.utm.my/li/](https://fke.utm.my/li/)
4. UTM School of Undergraduate Studies — Industrial Training. [https://ugs.utm.my/industrial-training-li/](https://ugs.utm.my/industrial-training-li/)
5. Google AI for Developers — Gemini API Documentation. [https://ai.google.dev/gemini-api/docs](https://ai.google.dev/gemini-api/docs)
6. Qwen2.5-1.5B-Instruct Model Card. [https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
7. OpenAI — GPT-5.4 mini Model Documentation. [https://developers.openai.com/api/docs/models/gpt-5.4-mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini)

---

**Project:** InternAssistant  
**Course:** SAIA3113 Artificial Intelligence Engineering  
**Repository:** [https://github.com/nazmi-00/ai-engineering-InternAssistant](https://github.com/nazmi-00/ai-engineering-InternAssistant)