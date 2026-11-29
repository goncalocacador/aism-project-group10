
import json


class AssessorAgent:

    def __init__(self, organization_path):
        self.organization_path = organization_path
        self.organization = None

    def load_organization(self):
        with open(self.organization_path, "r", encoding="utf-8") as file:
            self.organization = json.load(file)

        return self.organization

    def evaluate(self, task):
        if self.organization is None:
            self.load_organization()

        required_fields = [
            "task_id",
            "criterion_id",
            "criterion_name",
            "description",
            "field",
            "required_value",
            "mandatory"
        ]

        for field in required_fields:
            if field not in task:
                raise ValueError(
                    f"Task is missing the field: {field}"
                )

        organization_field = task["field"]
        required_value = task["required_value"]

        if organization_field not in self.organization:
            status = "needs_evidence"
            justification = (
                f"The organization does not provide "
                f"the information: {organization_field}."
            )
            observed_value = None

        else:
            observed_value = self.organization[organization_field]

            if observed_value is None:
                status = "needs_evidence"
                justification = (
                    f"The required evidence for "
                    f"{organization_field} has not been provided."
                )

            elif isinstance(required_value, bool):
                if observed_value == required_value:
                    status = "met"
                    justification = (
                        f"The organization satisfies the requirement "
                        f"for {organization_field}."
                    )
                else:
                    status = "not_met"
                    justification = (
                        f"The organization does not satisfy the "
                        f"requirement for {organization_field}."
                    )

            elif isinstance(required_value, (int, float)):
                if (
                    isinstance(observed_value, bool)
                    or not isinstance(observed_value, (int, float))
                ):
                    status = "needs_evidence"
                    justification = (
                        f"The information provided for "
                        f"{organization_field} is invalid."
                    )

                elif observed_value >= required_value:
                    status = "met"
                    justification = (
                        f"The organization meets the minimum "
                        f"required value of {required_value}."
                    )

                else:
                    status = "not_met"
                    justification = (
                        f"The organization does not meet the minimum "
                        f"required value of {required_value}."
                    )

            elif isinstance(required_value, str):
                if (
                    isinstance(observed_value, str)
                    and observed_value.strip().casefold()
                    == required_value.strip().casefold()
                ):
                    status = "met"
                    justification = (
                        f"The organization's {organization_field} "
                        f"matches the required value."
                    )
                else:
                    status = "not_met"
                    justification = (
                        f"The organization's {organization_field} "
                        f"does not match the required value."
                    )

            else:
                status = "needs_evidence"
                justification = (
                    f"The requirement for {organization_field} "
                    f"could not be evaluated."
                )

        
        return {
            "task_id": task["task_id"],
            "criterion_id": task["criterion_id"],
            "criterion_name": task["criterion_name"],
            "description": task["description"],
            "field": task["field"],
            "status": status,
            "justification": justification,
            "mandatory": task["mandatory"],
            "observed_value": observed_value
        }