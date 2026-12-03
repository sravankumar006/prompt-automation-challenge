import statistics
import time
import tracemalloc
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


def test_lcel_orchestration_latency_across_all_chains(mock_t1_llm, mock_t2_llm, mock_t3_llm) -> None:
    chains = [
        (EcommerceChain(llm=mock_t1_llm), "Evaluate automated e-commerce inventory workflows."),
        (MedicalChain(llm=mock_t2_llm), "Assess safety of clinical decision support automation."),
        (QuantumChain(llm=mock_t3_llm), "Compare AI and Quantum computing across criticality levels."),
    ]

    latencies_ms: list[float] = []
    for _ in range(20):
        for chain, query in chains:
            start = time.perf_counter()
            chain.run(query)
            latencies_ms.append((time.perf_counter() - start) * 1000)

    mean_ms = statistics.mean(latencies_ms)
    p95_ms = sorted(latencies_ms)[int(len(latencies_ms) * 0.95)]

    assert mean_ms < 15.0, f"Mean orchestration latency too high: {mean_ms:.2f}ms"
    assert p95_ms < 30.0, f"P95 orchestration latency too high: {p95_ms:.2f}ms"


def test_report_formatting_and_export_memory_efficiency(
    tmp_path: Path, monkeypatch, mock_t1_llm, mock_t2_llm, mock_t3_llm
) -> None:
    monkeypatch.setattr("src.utils.exporter.REPORTS_DIR", tmp_path)

    t1 = EcommerceChain(llm=mock_t1_llm).run("E-commerce memory benchmark query")
    t2 = MedicalChain(llm=mock_t2_llm).run("Medical memory benchmark query")
    t3 = QuantumChain(llm=mock_t3_llm).run("Quantum memory benchmark query")

    tracemalloc.start()
    start = time.perf_counter()

    save_single_report("t1.md", format_task1_markdown(t1), t1.model_dump())
    save_single_report("t2.md", format_task2_markdown(t2), t2.model_dump())
    save_single_report("t3.md", format_task3_markdown(t3), t3.model_dump())

    elapsed_ms = (time.perf_counter() - start) * 1000
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert elapsed_ms < 100.0
    assert peak_bytes < 2 * 1024 * 1024  # Under 2 MB peak allocation