from pathlib import Path
from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.utils.exporter import save_all_reports


def test_all_chains_and_report_export(tmp_path: Path, monkeypatch, mock_t1_llm, mock_t2_llm, mock_t3_llm) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    t1 = EcommerceChain(llm=mock_t1_llm).run("E-commerce automation query")
    t2 = MedicalChain(llm=mock_t2_llm).run("Medical automation query")
    t3 = QuantumChain(llm=mock_t3_llm).run("Quantum vs AI query")

    assert t1.is_possible is True
    assert len(t2.pros) == 5 and len(t2.cons) == 5
    assert len(t3.ai_comparison_points) == 5 and len(t3.quantum_comparison_points) == 5

    save_all_reports(t1, t2, t3, {"task1_seconds": 0.1, "task2_seconds": 0.1, "task3_seconds": 0.1})
    assert (tmp_path / "task1_ecommerce.md").exists()
    assert (tmp_path / "task2_medical.md").exists()
    assert (tmp_path / "task3_quantum.md").exists()
    assert (tmp_path / "submission_package.json").exists()