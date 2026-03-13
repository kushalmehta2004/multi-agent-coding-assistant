import argparse

from orchestrator.orchestrator import Orchestrator


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Multi-Agent Coding Assistant pipeline")
    parser.add_argument("--task", required=True, help="Task description")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    orchestrator = Orchestrator()
    output = orchestrator.run(args.task)

    print("=== DESIGN SUMMARY ===")
    print(output.design.design_summary)
    print("\n=== GENERATED CODE ===")
    print(output.code.code)
    print("\n=== REVIEW ===")
    print(f"Approved: {output.review.approved}")
    print(f"Issues: {output.review.issues}")
    print("\n=== TESTS ===")
    print(output.tests.test_cases_described)
    print("\n=== EXECUTION ===")
    print(output.results.model_dump())


if __name__ == "__main__":
    main()
