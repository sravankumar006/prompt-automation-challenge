# Prompt Automation Challenge (LangChain + Gemini)

A modular, production-grade Python CLI and automation pipeline built with **LangChain Expression Language (LCEL)**, **Google Gemini**, and **Pydantic v2** to analyze AI and Quantum Computing automation across low-, medium-, and high-criticality domains.

---

## Key Engineering Highlights

- **Modular Architecture (`src/`):** Clean separation of concerns across prompt templates (`src/prompts/`), LCEL execution pipelines (`src/chains/`), validation schemas (`src/schemas.py`), security filters (`src/security.py`), custom exceptions (`src/exceptions.py`), and dual-format report exporters (`src/utils/`).
- **LangChain LCEL & Strict Structured Outputs:** Chains `ChatPromptTemplate | llm.with_structured_output(Schema)` with `.with_retry()` (exponential jitter) and `.with_fallbacks()` to guarantee exact field structures, bullet counts, and fault tolerance.
- **Defense-in-Depth Input Security:**
  - Secret management via `.env` (excluded via `.gitignore`, documented via `.env.example`).
  - Unicode `NFKC` normalization, length bounds (`10–4000` chars), gibberish/numeric-only filtering, and prompt-injection pattern detection.
  - Strict separation of `"system"` instructions from `"human"` data wrapped in `<user_query>` XML delimiters.
- **Dual Report Generation (`outputs/` & `reports/`):** Automatically exports clean plain-text deliverables (`outputs/task1.txt`, `outputs/task2.txt`, `outputs/task3.txt`) alongside structured Markdown and JSON artifacts (`reports/`).
- **Automated CI Testing (`tests/` & `.github/workflows/tests.yml`):** Full `pytest` suite covering functional, unit, integration, validation, exception, and output verification, executed automatically on every push via GitHub Actions.

---

## Project Structure

```text
prompt-automation-challenge/
├── .github/
│   └── workflows/
│       └── tests.yml              # Automated GitHub Actions pytest CI pipeline
├── outputs/
│   ├── task1.txt                  # Plain-text report: E-commerce Automation
│   ├── task2.txt                  # Plain-text report: Medical Domain Automation
│   └── task3.txt                  # Plain-text report: Quantum Computing vs. AI
├── reports/
│   ├── task1_ecommerce.md / .json # Structured Markdown & JSON artifacts
│   ├── task2_medical.md / .json
│   └── task3_quantum.md / .json
├── src/
│   ├── chains/
│   │   ├── base.py                # Abstract BaseTaskChain (sanitization + LCEL + error wrapping)
│   │   ├── ecommerce.py           # Task 1: Medium-criticality e-commerce pipeline
│   │   ├── medical.py             # Task 2: High-criticality medical domain pipeline
│   │   └── quantum.py             # Task 3: Quantum vs. AI criticality pipeline
│   ├── prompts/
│   │   ├── task1_prompt.py        # Role-separated ChatPromptTemplate for Task 1
│   │   ├── task2_prompt.py        # Role-separated ChatPromptTemplate for Task 2
│   │   └── task3_prompt.py        # Role-separated ChatPromptTemplate for Task 3
│   ├── utils/
│   │   ├── exporter.py            # Markdown & JSON report formatter/exporter
│   │   └── txt_exporter.py        # Plain-text (.txt) converter/exporter for outputs/
│   ├── exceptions.py              # Custom domain exception hierarchy
│   ├── llm.py                     # Resilient Gemini model factory with retries & fallbacks
│   ├── schemas.py                 # Pydantic v2 models enforcing exact section & bullet counts
│   └── security.py                # Input sanitization, normalization & injection filtering
├── tests/
│   ├── conftest.py                # Shared mock RunnableLambda fixtures
│   ├── test_integration.py        # End-to-end LCEL, persistence, exception & live Gemini tests
│   ├── test_performance.py        # Pipeline orchestration overhead benchmarks
│   ├── test_schemas.py            # Pydantic exact-count constraint validation tests
│   ├── test_security.py           # Unit & validation tests for sanitization and API keys
│   ├── test_task1.py              # Functional & output section tests for Task 1
│   ├── test_task2.py              # Functional & output section tests for Task 2
│   └── test_task3.py              # Functional & output section tests for Task 3
├── .env.example                   # Environment variable template
├── .gitignore
├── main.py                        # Interactive CLI entrypoint
├── README.md
└── requirements.txt



Test Category	What Is Verified	                                                                Test File(s)
Functional  	Each task produces complete, structured domain analysis	                            test_task1.py, test_task2.py, test_task3.py
Unit	        Input sanitization, API key validation, and formatting helpers work in isolation	test_security.py, test_performance.py
Integration	    LangChain ChatPromptTemplate | llm connects with Gemini and persists artifacts	    test_integration.py
Validation	    Empty, short, numeric-only, gibberish, oversized, and wrong-count inputs fail fast	test_security.py, test_schemas.py
Exception	    Missing API keys and simulated API/network timeouts raise typed exceptions	        test_security.py, test_integration.py
Output	        All required numbered sections and 5-point lists appear in exported reports	        test_task1.py, test_task2.py, test_task3.py