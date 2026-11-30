import time
from src.chains.ecommerce import EcommerceChain
from src.chains.medical import MedicalChain
from src.chains.quantum import QuantumChain
from src.exceptions import PromptAutomationError
from src.utils.exporter import save_all_reports

TASK_1_PROMPT = (
    "Is it possible to automate medium criticality tasks like ecommerce related tasks "
    "using AI? Is there any risk and is it possible to mitigate this risk?"
)

TASK_2_PROMPT = (
    "Is it possible and safe to automate high criticality tasks like medical domain? "
    "Provide 5 bullet points each with Pros and cons. Is there any risk and is it "
    "possible to mitigate the risk?"
)

TASK_3_PROMPT = (
    "Is it possible to automate low, medium, high criticality tasks using Quantum computing "
    "technology? Provide 5 bullet points each comparing AI technology with Quantum computing."
)


def main() -> None:
    try:
        metrics: dict[str, float] = {}

        print("Running Task 1 (E-Commerce)...")
        t0 = time.perf_counter()
        t1_result = EcommerceChain().run(TASK_1_PROMPT)
        metrics["task1_seconds"] = round(time.perf_counter() - t0, 2)

        print("Running Task 2 (Medical Domain)...")
        t0 = time.perf_counter()
        t2_result = MedicalChain().run(TASK_2_PROMPT)
        metrics["task2_seconds"] = round(time.perf_counter() - t0, 2)

        print("Running Task 3 (Quantum vs AI)...")
        t0 = time.perf_counter()
        t3_result = QuantumChain().run(TASK_3_PROMPT)
        metrics["task3_seconds"] = round(time.perf_counter() - t0, 2)

        save_all_reports(t1_result, t2_result, t3_result, metrics)
        print(f"Done! Reports saved to reports/ | Latencies: {metrics}")

    except PromptAutomationError as err:
        print(f"Pipeline Error: {err}")
    except Exception as err:
        print(f"Unexpected Error: {err}")


if __name__ == "__main__":
    main()