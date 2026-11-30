
class CompilerAgent:

    def compile(self, assessment_results, missing_evidence,
                organization_name=None, tender_title=None):

        required_statuses = {"met", "not_met", "needs_evidence"}

        for result in assessment_results:
            if "status" not in result or result["status"] not in required_statuses:
                raise ValueError("Invalid assessment result.")

        mandatory_not_met = [
            result for result in assessment_results
            if result["mandatory"] and result["status"] == "not_met"
        ]

        mandatory_needs_evidence = [
            result for result in assessment_results
            if result["mandatory"] and result["status"] == "needs_evidence"
        ]

        if mandatory_not_met:
            final_decision = "not_eligible"
            summary = (
                "The organization is not eligible because "
                "at least one mandatory criterion was not met."
            )

        elif mandatory_needs_evidence:
            final_decision = "eligible_pending_evidence"
            summary = (
                "The organization's eligibility is pending the "
                "submission of mandatory missing evidence."
            )

        else:
            final_decision = "eligible"
            summary = (
                "The organization meets all mandatory eligibility criteria."
            )

        report = {
            "organization_name": organization_name,
            "tender_title": tender_title,
            "final_decision": final_decision,
            "summary": summary,
            "criteria": assessment_results,
            "missing_evidence": missing_evidence,
            "statistics": {
                "total_criteria": len(assessment_results),
                "met": sum(
                    r["status"] == "met" for r in assessment_results
                ),
                "not_met": sum(
                    r["status"] == "not_met" for r in assessment_results
                ),
                "needs_evidence": sum(
                    r["status"] == "needs_evidence"
                    for r in assessment_results
                ),
                "missing_evidence": len(missing_evidence)
            }
        }

        return report