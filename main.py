import json

from agents.manager import ManagerAgent
from agents.assessor import AssessorAgent
from agents.evidence_lister import EvidenceListerAgent
from agents.compiler import CompilerAgent


def main():

    manager = ManagerAgent("data/tender.json")
    tender = manager.load_tender()
    tasks = manager.create_tasks()

    assessor = AssessorAgent("data/organization.json")
    assessment_results = [
        assessor.evaluate(task)
        for task in tasks
    ]

    evidence_lister = EvidenceListerAgent()
    missing_evidence = evidence_lister.identify_missing_evidence(
        assessment_results
    )

    with open("data/organization.json", "r", encoding="utf-8") as file:
        organization = json.load(file)

    compiler = CompilerAgent()
    report = compiler.compile(
        assessment_results,
        missing_evidence,
        organization["name"],
        tender["title"]
    )

    with open("outputs/report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("=== TENDER ELIGIBILITY SCREENER ===")
    print("Organização:", organization["name"])
    print("Concurso:", tender["title"])
    print("Critérios avaliados:", report["statistics"]["total_criteria"])
    print("Critérios cumpridos:", report["statistics"]["met"])
    print("Critérios não cumpridos:", report["statistics"]["not_met"])
    print("Critérios a necessitar de evidências:",
          report["statistics"]["needs_evidence"])
    print("Decisão final:", report["final_decision"])
    print("Relatório guardado em: outputs/report.json")


if __name__ == "__main__":
    main()