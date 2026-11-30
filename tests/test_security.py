from pathlib import Path
from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.utils.exporter import (
    format_task1_markdown,
    format_task2_markdown,
    format_task3_markdown,
    save_single_report,
)


def test_all_chains_and_report_export(
    tmp_path: Path, monkeypatch, mock_t1_llm, mock_t2_llm, mock_t3_llm
) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    t1 = EcommerceChain(llm=mock_t1_llm).run("E-commerce automation query")
    t2 = MedicalChain(llm=mock_t2_llm).run("Medical automation query")
    t3 = QuantumChain(llm=mock_t3_llm).run("Quantum vs AI query")

    assert len(t1.examples) == 5
    assert len(t2.pros) == 5 and len(t2.cons) == 5
    assert len(t3.ai_comparison_points) == 5 and len(t3.quantum_comparison_points) == 5

    save_single_report("task1_ecommerce.md", format_task1_markdown(t1), t1.model_dump())
    save_single_report("task2_medical.md", format_task2_markdown(t2), t2.model_dump())
    save_single_report("task3_quantum.md", format_task3_markdown(t3), t3.model_dump())

    assert (tmp_path / "task1_ecommerce.md").exists()
    assert (tmp_path / "task1_ecommerce.json").exists()
    assert (tmp_path / "task2_medical.md").exists()