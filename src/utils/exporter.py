import json
from pathlib import Path
from src.schemas import Task1EcommerceOutput, Task2MedicalOutput, Task3QuantumOutput

REPORTS_DIR = Path("reports")


def format_task1_markdown(t1: Task1EcommerceOutput) -> str:
    examples_md = "\n\n".join(
        f"{idx}. **{ex.title}**\n"
        f"  - *Description:* {ex.description}\n"
        f"  - *Automation Level:* {ex.automation_level}"
        for idx, ex in enumerate(t1.examples, start=1)
    )
    risks_md = "\n\n".join(
        f"#### Risk {idx}: {r.title}\n"
        f"- **Risk Description:** {r.description}\n"
        f"- **Likelihood:** {r.likelihood}\n"
        f"- **Impact:** {r.impact}\n"
        f"- **Affected Business Operation:** {r.affected_operation}"
        for idx, r in enumerate(t1.risks, start=1)
    )
    mitigations_md = "\n\n".join(
        f"#### Mitigation for Risk {idx}: {m.risk_title}\n"
        f"- **Reduction/Prevention:** {m.reduction_prevention}\n"
        f"- **Technical Safeguards:** {m.technical_safeguards}\n"
        f"- **Human Intervention:** {m.human_intervention}"
        for idx, m in enumerate(t1.mitigations, start=1)
    )
    return (
        f"### 1. Feasibility of AI Automation\n\n{t1.feasibility_analysis}\n\n---\n\n"
        f"### 2. Five Practical E-commerce Automation Examples\n\n{examples_md}\n\n---\n\n"
        f"### 3. Major Risks and Challenges\n\n{risks_md}\n\n---\n\n"
        f"### 4. Risk Mitigation Strategies\n\n{mitigations_md}\n\n---\n\n"
        f"### 5. Final Conclusion\n\n{t1.final_conclusion}\n"
    )


def format_task2_markdown(t2: Task2MedicalOutput) -> str:
    pros_md = "\n".join(
        f"{i}. **{p.heading}:** {p.explanation}" for i, p in enumerate(t2.pros, start=1)
    )
    cons_md = "\n".join(
        f"{i}. **{c.heading}:** {c.explanation}" for i, c in enumerate(t2.cons, start=1)
    )
    risks_md = "\n\n".join(
        f"#### Risk {i}: {r.title}\n"
        f"- **Risk Description:** {r.description}\n"
        f"- **Likelihood:** {r.likelihood}\n"
        f"- **Impact:** {r.impact}\n"
        f"- **Affected Clinical Operation:** {r.affected_operation}"
        for i, r in enumerate(t2.risks, start=1)
    )
    mitigations_md = "\n\n".join(
        f"#### Mitigation for Risk {i}: {m.risk_title}\n"
        f"- **Reduction/Prevention:** {m.reduction_prevention}\n"
        f"- **Technical Safeguards:** {m.technical_safeguards}\n"
        f"- **Human Intervention:** {m.human_intervention}"
        for i, m in enumerate(t2.mitigations, start=1)
    )
    return (
        f"### 1. Feasibility & Safety Assessment\n\n{t2.is_possible_and_safe}\n\n---\n\n"
        f"### 2. Pros of Medical AI Automation (5 Points)\n\n{pros_md}\n\n---\n\n"
        f"### 3. Cons of Medical AI Automation (5 Points)\n\n{cons_md}\n\n---\n\n"
        f"### 4. Major Risks and Challenges\n\n{risks_md}\n\n---\n\n"
        f"### 5. Risk Mitigation Strategies\n\n{mitigations_md}\n\n---\n\n"
        f"### 6. Final Conclusion\n\n{t2.final_conclusion}\n"
    )


def format_task3_markdown(t3: Task3QuantumOutput) -> str:
    ai_md = "\n".join(
        f"{i}. **{a.heading}:** {a.explanation}"
        for i, a in enumerate(t3.ai_comparison_points, start=1)
    )
    q_md = "\n".join(
        f"{i}. **{q.heading}:** {q.explanation}"
        for i, q in enumerate(t3.quantum_comparison_points, start=1)
    )
    return (
        f"### 1. Introduction: AI vs. Quantum Computing\n\n{t3.introduction}\n\n---\n\n"
        f"### 2. Automation Feasibility Across Criticality Tiers\n\n"
        f"- **Low-Criticality Tasks:** {t3.low_criticality_feasibility}\n\n"
        f"- **Medium-Criticality Tasks:** {t3.medium_criticality_feasibility}\n\n"
        f"- **High-Criticality Tasks:** {t3.high_criticality_feasibility}\n\n---\n\n"
        f"### 3. AI Technology Characteristics (5 Comparison Points)\n\n{ai_md}\n\n---\n\n"
        f"### 4. Quantum Computing Characteristics (5 Comparison Points)\n\n{q_md}\n\n---\n\n"
        f"### 5. Final Conclusion\n\n{t3.final_conclusion}\n"
    )


def save_single_report(filename: str, content: str, raw_data: dict) -> None:
    """Save an individual task report and JSON artifact to reports/."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    (REPORTS_DIR / filename).write_text(content, encoding="utf-8")
    json_name = filename.replace(".md", ".json")
    (REPORTS_DIR / json_name).write_text(json.dumps(raw_data, indent=2), encoding="utf-8")