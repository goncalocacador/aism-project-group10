
import json


class ManagerAgent:

    def __init__(self, tender_path):
        self.tender_path = tender_path
        self.tender = None

    def load_tender(self):
        with open(self.tender_path, "r", encoding="utf-8") as file:
            self.tender = json.load(file)

        if "criteria" not in self.tender:
            raise ValueError("The tender does not contain any criteria.")

        if not isinstance(self.tender["criteria"], list):
            raise ValueError("Tender criteria must be a list.")

        return self.tender

    def create_tasks(self):
        if self.tender is None:
            self.load_tender()

        tasks = []

        for index, criterion in enumerate(self.tender["criteria"], start=1):
            required_fields = [
                "id",
                "name",
                "description",
                "field",
                "required_value",
                "mandatory"
            ]

            for field in required_fields:
                if field not in criterion:
                    raise ValueError(
                        f"Criterion {index} is missing the field: {field}"
                    )

            task = {
                "task_id": f"TASK-{index:03d}",
                "criterion_id": criterion["id"],
                "criterion_name": criterion["name"],
                "description": criterion["description"],
                "field": criterion["field"],
                "required_value": criterion["required_value"],
                "mandatory": criterion["mandatory"]
            }

            tasks.append(task)

        return tasks