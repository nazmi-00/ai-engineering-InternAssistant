
# ai-engineering-InternAssistant
# InternAssistant: A Retrieval-Based AI Assistant for University Internship Information

> An AI assistant that helps university students find internship requirements, application procedures, required documents and guidelines using official university documents.

## 1. Project Overview

### Problem Statement

University students may find it difficult and time-consuming to locate internship information because requirements, application procedures and guidelines are distributed across different university websites and documents.

Students may need to search through multiple sources to find answers to specific questions. This project proposes a document-grounded AI assistant that retrieves relevant information from official university documents and provides answers with supporting source references.

### Evidence of the Problem

- UTM Faculty of Computing provides industrial training resources, including internship-related documents and forms.
  Source: https://fkt.utm.my/li/resources/

- UTM Faculty of Electrical Engineering provides industrial training information through a separate faculty website.
  Source: https://fke.utm.my/li/

### Existing Approaches

1. **University internship websites:** Provide internship information, but students may need to navigate different pages and documents manually.
2. **Retrieval-Augmented Generation (RAG):** Combines information retrieval with language generation. Answer quality depends on retrieval accuracy and the quality of the retrieved information.
3. **General-purpose AI assistants:** Can answer natural-language questions, but may provide unsupported or outdated information without document retrieval and source verification.

Reference: Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.
https://arxiv.org/abs/2005.11401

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

- UTM Faculty of Computing — https://fkt.utm.my/li/resources/
- UTM Faculty of Electrical Engineering — https://fke.utm.my/li/
- UTM School of Undergraduate Studies — https://ugs.utm.my/industrial-training-li/

### Selected Document for Initial Pipeline

| Item | Description |
|---|---|
| Document | GarisPanduanLI.pdf |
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
| Project Scope | [View Project Scope](docs/week1_project_scope.md) |
| Observation Sheet | [View Observation Sheet](docs/week1_observation_sheet.md) |
| System Map | [View System Map](docs/week1_system_map.jpeg) |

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
| RAI1 | Provide grounded answers supported by official documents. |
| RAI2 | Handle out-of-scope questions appropriately. |
| RAI3 | Provide verifiable source citations. |

### Deliverables

| Document | Link |
|---|---|
| Requirements | [View Requirements](docs/week2_requirements.md) |
| Architecture Decisions | [View Architecture Decisions](docs/week2_architecture_decisions.md) |
| Architecture Diagram | [View Architecture Diagram](docs/week2_architecture_v1.png) |
| Evaluation Criteria | [View Evaluation Criteria](docs/week2_evaluation_criteria.md) |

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
| Data Inventory | [View Data Inventory](docs/week3_data_inventory.md) |
| Pipeline Decisions | [View Pipeline Decisions](docs/week3_pipeline_decisions.md) |
| Pipeline Diagram | [View Pipeline Diagram](docs/week3_pipeline_diagram.png) |
| Pipeline Notebook | [View Notebook](notebooks/week3_pipeline.ipynb) |

### Execution Scripts

Run from the project root:

```powershell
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

[View Week 4 Data Quality Report](docs/week4_data_quality_report.md)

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

[View Week 5 Candidate Comparison](docs/week5_candidate_comparison.md)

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
| Model Selection Decision Record | [View Decision Record](docs/week5_model_selection_decision_record.md) |
| PDF Decision Record | [View PDF Report](docs/week5_model_selection_decision_record.pdf) |
| Candidate Comparison | [View Candidate Comparison](docs/week5_candidate_comparison.md) |
| Evaluation Script | [View Evaluation Script](evaluation/week5_model_evaluation.py) |

Private evaluation files and raw model results are excluded from GitHub.

**Status:** Preliminary model selection completed. Further system-level testing is required.

---

## 9. Overall Evaluation Targets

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

These are system-level evaluation targets. The Week 5 model-only results do not demonstrate that these targets have been achieved.

---

## 10. Current Project Status and Next Steps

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

### Outstanding Activities

1. Verify the current validity of the UTM internship guideline.
2. Improve missing section metadata.
3. Expand the knowledge base using verified documents.
4. Develop document retrieval and semantic search.
5. Integrate the selected model into the web application.
6. Implement source citations and insufficient-information handling.
7. Evaluate retrieval quality and complete application performance.
8. Conduct the full system-level evaluation against EC1–EC5.

---

## 11. Project Repository Structure

```text
ai-engineering-InternAssistant/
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
│   └── week5_model_selection_decision_record.md
│
├── evaluation/
│   └── week5_model_evaluation.py
│
├── notebooks/
│   └── week3_pipeline.ipynb
│
├── prompts/
│
├── src/
│   ├── prepare_chunks.py
│   └── create_pipeline_manifest.py
│
├── .gitignore
└── README.md
```

*Note: This is a summary of the main project structure. Some local files, including private evaluation data and results, are intentionally excluded from GitHub.*

---

## 12. Project References

1. Lewis, P. et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. https://arxiv.org/abs/2005.11401
2. UTM Faculty of Computing — Industrial Training Resources. https://fkt.utm.my/li/resources/
3. UTM Faculty of Electrical Engineering — Industrial Training. https://fke.utm.my/li/
4. UTM School of Undergraduate Studies — Industrial Training. https://ugs.utm.my/industrial-training-li/
5. Google AI for Developers — Gemini API Documentation. https://ai.google.dev/gemini-api/docs
6. Qwen2.5-1.5B-Instruct Model Card. https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
7. OpenAI — GPT-5.4 mini Model Documentation. https://developers.openai.com/api/docs/models/gpt-5.4-mini

---

**Project:** InternAssistant  
**Course:** SAIA3113 Artificial Intelligence Engineering  
**Repository:** https://github.com/nazmi-00/ai-engineering-InternAssistant
