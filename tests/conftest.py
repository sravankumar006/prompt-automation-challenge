import pytest
from langchain_core.runnables import RunnableLambda
from src.schemas import (
    DetailedBullet,
    EcommerceExample,
    MitigationItem,
    RiskItem,
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


@pytest.fixture
def mock_t1_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task1EcommerceOutput(
            feasibility_analysis="AI automation is highly feasible with Human-in-the-Loop guardrails.",
            examples=[
                EcommerceExample(
                    title=f"Example {i} (Full Automation)",
                    description="Detailed e-commerce workflow description.",
                    automation_level="Full Automation",
                )
                for i in range(1, 6)
            ],
            risks=[
                RiskItem(
                    title=f"Risk {i}",
                    description="Detailed risk description.",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Operations",
                )
                for i in range(1, 4)
            ],
            mitigations=[
                MitigationItem(
                    risk_title=f"Risk {i}",
                    reduction_prevention="Policy control",
                    technical_safeguards="Automated guardrail",
                    human_intervention="Human review trigger",
                )
                for i in range(1, 4)
            ],
            final_conclusion="Hybrid operating model ensures safe e-commerce automation.",
        )
    )


@pytest.fixture
def mock_t2_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task2MedicalOutput(
            is_possible_and_safe="Safe for clinician decision support; unsafe for autonomous diagnosis.",
            pros=[
                DetailedBullet(heading=f"Pro {i}", explanation="Detailed clinical benefit.")
                for i in range(1, 6)
            ],
            cons=[
                DetailedBullet(heading=f"Con {i}", explanation="Detailed clinical limitation.")
                for i in range(1, 6)
            ],
            risks=[
                RiskItem(
                    title=f"Risk {i}",
                    description="Detailed clinical risk description.",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Clinical Care",
                )
                for i in range(1, 4)
            ],
            mitigations=[
                MitigationItem(
                    risk_title=f"Risk {i}",
                    reduction_prevention="Regulatory policy",
                    technical_safeguards="Confidence threshold guardrail",
                    human_intervention="Mandatory physician sign-off",
                )
                for i in range(1, 4)
            ],
            final_conclusion="Clinician-in-the-loop governance ensures safe medical AI deployment.",
        )
    )


@pytest.fixture
def mock_t3_llm() -> RunnableLambda:
    return RunnableLambda(
        lambda _: Task3QuantumOutput(
            introduction="AI and Quantum Computing solve fundamentally different computational problems.",
            low_criticality_feasibility="Classical AI dominates low-criticality automation.",
            medium_criticality_feasibility="Hybrid quantum optimization applies to niche routing problems.",
            high_criticality_feasibility="Quantum excels at molecular simulation and cryptography R&D.",
            ai_comparison_points=[
                DetailedBullet(heading=f"AI Point {i}", explanation="Classical AI characteristic.")
                for i in range(1, 6)
            ],
            quantum_comparison_points=[
                DetailedBullet(heading=f"Quantum Point {i}", explanation="Quantum characteristic.")
                for i in range(1, 6)
            ],
            final_conclusion="Quantum computing complements rather than replaces classical AI.",
        )
    )