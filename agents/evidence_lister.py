
class EvidenceListerAgent:

    def identify_missing_evidence(self, assessment_results):
        missing_evidence = []

        for result in assessment_results:

            if result["status"] == "needs_evidence":
                evidence = {
                    "criterion_id": result["criterion_id"],
                    "criterion_name": result["criterion_name"],
                    "description": result["description"],
                    "field": result["field"],
                    "mandatory": result["mandatory"],
                    "reason": result["justification"],
                    "observed_value": result["observed_value"]
                }

                missing_evidence.append(evidence)

        return missing_evidence