# Publication gate

The local gate is `repro/src/publication_gate.py`. It checks the checked-in
evidence without launching a paper-scale OT or graph campaign:

```bash
python3 repro/src/publication_gate.py --skip-producers
```

It requires:

- the normalized project and repository name;
- the corrected OpenReview paper record, authors, citation, and explicit legacy
  arXiv correction;
- the C1 producer summary and independent verifier to pass;
- C2/C3 to be labeled as not reproduced locally;
- status, claim, source, branch, research-log, citation, and thank-you docs;
- no tracked top-level `.trackio` state, token-like value, private key, or
  machine-specific absolute path; and
- no fabricated source checksum or unverified PDF mirror.

The gate writes `outputs/publication_gate.json`. It is a scoped evidence and
hygiene check, not a full-paper reproduction certificate or ICML score.
