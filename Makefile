.PHONY: test mutants regen

test:
	python3 -m pytest -q

mutants:
	python3 scripts/mutants.py

regen:
	python3 scripts/regen.py

.PHONY: selftest
selftest: mutants  ## planted-bug run: every planted bug must be caught
