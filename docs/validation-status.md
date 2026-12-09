# Validation Status

| Status | Meaning |
|---|---|
| DESIGN VALIDATED | The design was reviewed against the book and sources; nothing executed |
| STATICALLY VALIDATED | Files parse and lint; nothing executed |
| LOCALLY VALIDATED | Executed on a local machine with the stated versions and passed |
| CLOUD VALIDATION REQUIRED | Needs a real Claude channel (direct API, Amazon Bedrock or Google Cloud); not executed |
| EXECUTION VALIDATION REQUIRED | Not yet executed in the stated environment |

## Results on 2026-12-09
Environment: Linux container, Python 3.13.18, pytest 8.4.2, PyYAML 6.0.3. Synthetic data only.

Local proof sequence: **20 of 20 labs passed** (starter, solution, break it safely, prove the fix, evidence manifest). Every break overlay failed for its named rule.

| Lab | Local sequence | Optional live probe | GitHub Actions |
|---|---|---|---|
| 0.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 1.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 2.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 3.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 4.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 5.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED | EXECUTION VALIDATION REQUIRED |
| 6.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED | EXECUTION VALIDATION REQUIRED |
| 7.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 8.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 9.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 10.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 11.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 12.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED | EXECUTION VALIDATION REQUIRED |
| 13.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 14.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 15.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 16.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED | EXECUTION VALIDATION REQUIRED |
| 17.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 18.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| Capstone | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
