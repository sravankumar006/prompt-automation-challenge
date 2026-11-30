import json
from pathlib import Path
from src.schemas import Task1EcommerceOutput, Task2MedicalOutput, Task3QuantumOutput

REPORTS_DIR = Path("reports")


def save_all_reports(
    t1: Task1EcommerceOutput,
    t2: Task2MedicalOutput,
    t3: Task3QuantumOutput,
    metrics: dict[str, float],
) -> None:
    """Export all task responses and execution metrics into the reports/ directory."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    t1_md = (
        "# Task 1: Medium-Criticality E-Commerce Automation\n\n"
        f"**Is Automation Possible?** {'Yes' if t1.is_possible else 'No'}\n\n"
        f"## Feasibility Analysis\n{t1.feasibility_analysis}\n\n"
        "## Identified Risks\n" + "\n".join(f"- {r}" for r in t1.risks) + "\n\n"
        "## Mitigation Strategies\n" + "\n".join(f"- {m}" for m in t1.mitigations) + "\n"
    )
    (REPORTS_DIR / "task1_ecommerce.md").write_text(t1_md, encoding="utf-8")

    t2_md = (
        "# Task 2: High-Criticality Medical Domain Automation\n\n"
        f"## Feasibility & Safety Assessment\n{t2.is_possible_and_safe}\n\n"
        "## Pros (5 Points)\n" + "\n".join(f"- {p}" for p in t2.pros) + "\n\n"
        "## Cons (5 Points)\n" + "\n".join(f"- {c}" for c in t2.cons) + "\n\n"
        "## Identified Risks\n" + "\n".join(f"- {r}" for r in t2.risks) + "\n\n"
        "## Mitigation Strategies\n" + "\n".join(f"- {m}" for m in t2.mitigations) + "\n"
    )
    (REPORTS_DIR / "task2_medical.md").write_text(t2_md, encoding="utf-8")

    t3_md = (
        "# Task 3: Quantum Computing Automation & AI Comparison\n\n"
        f"## Low Criticality Tasks\n{t3.low_criticality_feasibility}\n\n"
        f"## Medium Criticality Tasks\n{t3.medium_criticality_feasibility}\n\n"
        f"## High Criticality Tasks\n{t3.high_criticality_feasibility}\n\n"
        "## AI Technology (5 Comparison Points)\n"
        + "\n".join(f"- {a}" for a in t3.ai_comparison_points)
        + "\n\n"
        "## Quantum Computing (5 Comparison Points)\n"
        + "\n".join(f"- {q}" for q in t3.quantum_comparison_points)
        + "\n"
    )
    (REPORTS_DIR / "task3_quantum.md").write_text(t3_md, encoding="utf-8")

    (REPORTS_DIR / "execution_metrics.json").write_text(
        json.dumps(metrics, indent=2), encoding="utf-8"
    )

    package = {
        "task1_ecommerce": t1.model_dump(),
        "task2_medical": t2.model_dump(),
        "task3_quantum": t3.model_dump(),
    }
    (REPORTS_DIR / "submission_package.json").write_text(
        json.dumps(package, indent=2), encoding="utf-8"
    )