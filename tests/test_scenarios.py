import json
import os
import tempfile
import unittest

from agents.manager import ManagerAgent
from agents.assessor import AssessorAgent
from agents.evidence_lister import EvidenceListerAgent
from agents.compiler import CompilerAgent


class TestEligibilityScenarios(unittest.TestCase):

    def setUp(self):
        manager = ManagerAgent("data/tender.json")
        self.tasks = manager.create_tasks()

        with open("data/organization.json", "r", encoding="utf-8") as file:
            self.base_organization = json.load(file)

    def run_scenario(self, organization_data):

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".json",
            delete=False
        ) as file:
            json.dump(organization_data, file)
            organization_path = file.name

        try:
            assessor = AssessorAgent(organization_path)

            assessment_results = [
                assessor.evaluate(task)
                for task in self.tasks
            ]

            evidence_lister = EvidenceListerAgent()
            missing_evidence = (
                evidence_lister.identify_missing_evidence(
                    assessment_results
                )
            )

            compiler = CompilerAgent()

            report = compiler.compile(
                assessment_results,
                missing_evidence,
                organization_data["name"],
                "Digital Transformation Grant"
            )

            return report

        finally:
            os.remove(organization_path)

    def test_all_criteria_met(self):

        organization = self.base_organization.copy()
        organization["financial_statement"] = True

        report = self.run_scenario(organization)

        self.assertEqual(report["final_decision"], "eligible")
        self.assertEqual(report["statistics"]["not_met"], 0)
        self.assertEqual(report["statistics"]["needs_evidence"], 0)

    def test_mandatory_criterion_not_met(self):

        organization = self.base_organization.copy()
        organization["annual_revenue"] = 50000
        organization["financial_statement"] = True

        report = self.run_scenario(organization)

        self.assertEqual(report["final_decision"], "not_eligible")
        self.assertGreater(report["statistics"]["not_met"], 0)

    def test_missing_mandatory_documentation(self):

        organization = self.base_organization.copy()
        organization["financial_statement"] = None

        report = self.run_scenario(organization)

        self.assertEqual(
            report["final_decision"],
            "eligible_pending_evidence"
        )

        self.assertEqual(
            report["statistics"]["needs_evidence"],
            1
        )

        self.assertEqual(
            report["statistics"]["missing_evidence"],
            1
        )

    def test_ambiguous_or_invalid_information(self):

        organization = self.base_organization.copy()
        organization["annual_revenue"] = "approximately 150000"
        organization["financial_statement"] = True

        report = self.run_scenario(organization)

        self.assertEqual(
            report["final_decision"],
            "eligible_pending_evidence"
        )

        revenue_result = next(
            result for result in report["criteria"]
            if result["criterion_id"] == "C002"
        )

        self.assertEqual(revenue_result["status"], "needs_evidence")


if __name__ == "__main__":
    unittest.main()