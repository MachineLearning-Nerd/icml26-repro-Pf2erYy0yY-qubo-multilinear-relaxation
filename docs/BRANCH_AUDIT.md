# Branch audit

The original repository contained exactly one branch and one commit:

| Original branch | Original tip | Final branch | Role |
| --- | --- | --- | --- |
| `master` | `28db400ad5e57796bbc2afe203a827cdbfabf626` | `main` | Canonical publication surface: corrected paper provenance, the C1 mechanism audit, external-evidence boundary, and publication gate. |

There were no `orx/*`, release, or parallel experiment branches to map. The
old `master` ref is removed after the final `main` push; the GitHub branches
API is authoritative for the final tip.

All approved commits in the final repository use the exact identity:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```
