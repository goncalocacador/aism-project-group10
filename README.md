# The Tender Eligibility Screener
## Hierarchical Manager and Specialists

### 1. Project Overview

The Tender Eligibility Screener is a Python-based multi-agent system that evaluates whether an organization meets the eligibility criteria of a funding call. It uses a hierarchical architecture in which a Manager divides the eligibility criteria into individual tasks, specialized Assessors evaluate each criterion, an Evidence Lister identifies missing information, and a Compiler produces the final eligibility decision.

The system generates a criterion-by-criterion assessment, including each result, its justification, missing evidence, and the overall eligibility verdict.

### 2. System Architecture

The system follows a hierarchical multi-agent architecture composed of four agent types:

- **Manager:** Reads the tender criteria, organizes them into a numbered list, and creates one task for each criterion. The number of tasks depends on the criteria identified in the tender data.
- **Assessors:** Evaluate individual criteria using the organization's profile. Each assessment returns one of three possible statuses: `met`, `not_met`, or `needs_evidence`, together with a brief justification.
- **Evidence Lister:** Collects all assessment results marked as `needs_evidence` and produces a list of the documents or information still required.
- **Compiler:** Consolidates the assessment results and missing evidence, organizes the information, and determines the final eligibility decision.

A mandatory criterion marked as `not_met` overrides all other results and makes the organization ineligible.

### 3. Project Structure

```text
aism-project-group10/
│
├── agents/
│   ├── __init__.py
│   ├── manager.py
│   ├── assessor.py
│   ├── evidence_lister.py
│   └── compiler.py
│
├── data/
│   ├── tender.json
│   └── organization.json
│
├── outputs/
│   └── report.json
│
├── tests/
│   └── test_scenarios.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

### 4. Installation

#### Requirements

- Python 3.10 or newer.
- Git (if cloning the repository).
- No external Python packages, accounts, or API keys are required.

The project uses only Python standard library modules.

#### Clone the repository

```bash
git clone https://github.com/goncalocacador/aism-project-group10.git
cd aism-project-group10
```

#### Install dependencies

```bash
pip install -r requirements.txt
```

No additional packages are required.

### 5. Execution

Run the system from the root directory of the project:

```bash
python main.py
```

The system reads the tender criteria and organization profile, executes the agents, evaluates the criteria, identifies missing evidence, and generates the final report.

### 6. Expected Output

When the system runs successfully, it displays a summary similar to the following:

```text
=== TENDER ELIGIBILITY SCREENER ===
Organização: TechSolutions Portugal
Concurso: Digital Transformation Grant
Critérios avaliados: 5
Critérios cumpridos: 4
Critérios não cumpridos: 0
Critérios a necessitar de evidências: 1
Decisão final: eligible_pending_evidence
Relatório guardado em: outputs/report.json
```

The complete assessment is saved in:

```text
outputs/report.json
```

The report contains the organization name, tender title, final decision, assessment results, justifications, missing evidence, and statistics.

### 7. Test Scenarios

The system includes automated tests covering the following situations:

1. **All criteria met:** The organization satisfies all eligibility requirements.
2. **Mandatory criterion not met:** At least one mandatory requirement is not satisfied, resulting in an `not_eligible` decision.
3. **Missing mandatory documentation:** Required evidence is missing, resulting in an `eligible_pending_evidence` decision.
4. **Ambiguous or invalid information:** The system identifies information that cannot be reliably evaluated and requests additional evidence.

Run the automated tests with:

```bash
python -m unittest discover -s tests -v
```

### 8. Group Members

- **Gonçalo Caçador** — Student Number: 230001121
- **Vítor Caniço** — Student Number: 230001189

Course: Bachelor's Degree in Computer Engineering  
Subject: Intelligent Agents and Multi-Agent Systems  
Institution: Polytechnic Institute of Santarém
