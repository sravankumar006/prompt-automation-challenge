import pytest
from pydantic import ValidationError
from src.schemas import (
    DetailedBullet,
    MitigationItem,
    RiskItem,
    Task2MedicalOutput,
    Task3QuantumOutput,
)


def test_medical_schema_requires_exact_five_pros_and_cons() -> None:
    with pytest.raises(ValidationError):
        Task2MedicalOutput(
            is_possible_and_safe="Decision support only.",
            pros=[DetailedBullet(heading="Only 1", explanation="Too few items")],
            cons=[DetailedBullet(heading=f"Con {i}", explanation="Desc") for i in range(1, 6)],
            risks=[
                RiskItem(
                    title=f"Risk {i}",
                    description="Desc",
                    likelihood="Medium",
                    impact="High",
                    affected_operation="Clinical",
                )
                for i in range(1, 4)
            ],
            mitigations=[
                MitigationItem(
                    risk_title=f"Risk {i}",
                    reduction_prevention="Policy",
                    technical_safeguards="Guardrail",
                    human_intervention="Sign-off",
                )
                for i in range(1, 4)
            ],
            final_conclusion="Conclusion.",
        )


def test_quantum_schema_requires_exact_five_comparison_points() -> None:
    with pytest.raises(ValidationError):
        Task3QuantumOutput(
            introduction="Intro.",
            low_criticality_feasibility="No",
            medium_criticality_feasibility="Niche",
            high_criticality_feasibility="R&D",
            ai_comparison_points=[
                DetailedBullet(heading=f"AI {i}", explanation="Desc") for i in range(1, 7)
            ],
            quantum_comparison_points=[
                DetailedBullet(heading=f"Q {i}", explanation="Desc") for i in range(1, 6)
            ],
            final_conclusion="Conclusion.",
        )