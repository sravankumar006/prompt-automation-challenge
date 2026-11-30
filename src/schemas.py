from typing import List
from pydantic import BaseModel, Field


class Task1EcommerceOutput(BaseModel):
    is_possible: bool = Field(
        description="Whether medium-criticality e-commerce tasks can be automated using AI."
    )
    feasibility_analysis: str = Field(
        description="Detailed explanation of which e-commerce tasks AI can automate and how."
    )
    risks: List[str] = Field(
        min_length=3,
        description="Key operational, financial, and security risks of e-commerce AI automation.",
    )
    mitigations: List[str] = Field(
        min_length=3,
        description="Actionable technical and human-in-the-loop risk mitigation strategies.",
    )


class Task2MedicalOutput(BaseModel):
    is_possible_and_safe: str = Field(
        description="Nuanced assessment of feasibility vs safety for high-criticality medical automation."
    )
    pros: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 bullet points detailing the pros of automating medical tasks.",
    )
    cons: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 bullet points detailing the cons of automating medical tasks.",
    )
    risks: List[str] = Field(
        min_length=3,
        description="Key patient-safety, privacy, and liability risks.",
    )
    mitigations: List[str] = Field(
        min_length=3,
        description="Clinical, regulatory, and architectural safeguards to mitigate risks.",
    )


class Task3QuantumOutput(BaseModel):
    low_criticality_feasibility: str = Field(
        description="Feasibility of automating low-criticality tasks with Quantum computing."
    )
    medium_criticality_feasibility: str = Field(
        description="Feasibility of automating medium-criticality tasks with Quantum computing."
    )
    high_criticality_feasibility: str = Field(
        description="Feasibility of automating high-criticality tasks with Quantum computing."
    )
    ai_comparison_points: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 bullet points characterizing AI technology in comparison to Quantum computing.",
    )
    quantum_comparison_points: List[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly 5 bullet points characterizing Quantum computing in comparison to AI technology.",
    )