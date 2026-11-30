import pytest
from langchain_core.runnables import RunnableLambda
from src.schemas import Task1EcommerceOutput, Task2MedicalOutput, Task3QuantumOutput


@pytest.fixture
def mock_t1_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task1EcommerceOutput(
            is_possible=True,
            feasibility_analysis="AI automates catalog tagging, recommendations, and Tier-1 support.",
            risks=["Pricing errors", "Customer data leakage", "Hallucinated policies"],
            mitigations=["Deterministic price floors", "PII redaction", "RAG grounding"],
        )
    )


@pytest.fixture
def mock_t2_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task2MedicalOutput(
            is_possible_and_safe="Safe for clinician decision support; unsafe for autonomous diagnosis.",
            pros=["Faster triage", "24/7 intake", "Less admin burnout", "Literature synthesis", "Early anomaly alerts"],
            cons=["Hallucination risk", "Training bias", "Black-box reasoning", "Validation cost", "Liability gaps"],
            risks=["Misdiagnosis", "Privacy breach", "Automation bias"],
            mitigations=["Mandatory clinician sign-off", "HIPAA/DPDP encryption", "Clinical trials"],
        )
    )


@pytest.fixture
def mock_t3_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task3QuantumOutput(
            low_criticality_feasibility="Not practical; classical computing is vastly cheaper.",
            medium_criticality_feasibility="Limited to niche logistics/routing optimization.",
            high_criticality_feasibility="High value for cryptography and molecular simulation.",
            ai_comparison_points=["Classical GPUs", "Unstructured data", "Statistical learning", "Production-ready", "Scales with data"],
            quantum_comparison_points=["Cryogenic QPUs", "Combinatorial state spaces", "Superposition/entanglement", "NISQ experimental", "Requires error correction"],
        )
    )