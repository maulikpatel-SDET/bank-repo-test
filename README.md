# Demo Bank repo test (RSA first, then ML-DSA and ML-KEM)

The keys here are throwaway. Use a NEW PRIVATE repo and never use these keys anywhere else.

1. Create an empty private repo (example: `demo-bank-repo`) and clone it.
2. `./use-step.sh 1 /path/to/demo-bank-repo`, then commit and push.
3. Qryptive > Integrations > GitHub Action > Add repo. Choose **Full repo every run**. Add the secret `PQC_API_KEY` and the generated YAML in GitHub.
4. Wait for the run to finish. Refresh Readiness and Priorities. Fill the "After scan 1" column in `repo-results.csv`.
5. `./use-step.sh 2 /path/to/demo-bank-repo`, then commit and push. Fill "After scan 2".
6. Run the same workflow again with no change. Fill "After scan 3".

Your workflow file is not touched by `use-step.sh`.
Use "Issue new key" if you need a key. Do not use "Rotate": it stops all other repos from reporting.
Expected results come from the Qryptive help pages. If a result is different, first check that the scan was a full scan.
