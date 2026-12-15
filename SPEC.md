# SPEC

What the repo shows and the command that checks it. All data is synthetic.

| Claim | Check |
| --- | --- |
| Inventory, maturity, prioritization, build-vs-buy, business case, roadmap and KPI modules behave as the tests state | `make test` |
| Planted single-line bugs in roadmap, prioritize and kpi code each fail the tests | `make mutants` |
| Committed reports in `out/` and `ROADMAP.md` are rebuilt from `data/` with no diff | `make regen && git status --porcelain` |
| Two generation runs are byte-identical, the selftest passes, and no leak pattern is present | `bash scripts/verify.sh` |
