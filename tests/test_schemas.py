import pytest
from pydantic import ValidationError
from src.schemas import Task2MedicalOutput, Task3QuantumOutput


def test_medical_schema_requires_exact_five_pros_and_cons() -> None:
    with pytest.raises(ValidationError):
        Task2MedicalOutput(
            is_possible_and_safe="Decision support only.",
            pros=["Only 1", "Only 2"],
            cons=["1", "2", "3", "4", "5"],
            risks=["r1", "r2", "r3"],
            mitigations=["m1", "m2", "m3"],
        )


def test_quantum_schema_requires_exact_five_comparison_points() -> None:
    with pytest.raises(ValidationError):
        Task3QuantumOutput(
            low_criticality_feasibility="No",
            medium_criticality_feasibility="Niche",
            high_criticality_feasibility="R&D",
            ai_comparison_points=["1", "2", "3", "4", "5", "6"],
            quantum_comparison_points=["1", "2", "3", "4", "5"],
        )