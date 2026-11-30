PAPERS = flows-zh flows-en flows-audit

.PHONY: pdf checks experiments
pdf:
	@for name in $(PAPERS); do (cd paper && xelatex -halt-on-error "$$name.tex" && xelatex -halt-on-error "$$name.tex") || exit 1; done

checks:
	python scripts/bch.py
	python scripts/review_checks.py

experiments:
	OPENBLAS_NUM_THREADS=1 python scripts/experiments.py
