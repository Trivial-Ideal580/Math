PAPERS = flows-zh flows-en flows-guide flows-audit

.PHONY: pdf checks experiments
pdf:
	@for name in $(PAPERS); do xelatex -halt-on-error "$$name.tex" && xelatex -halt-on-error "$$name.tex" || exit 1; done

checks:
	python code/bch.py
	python code/review_checks.py

experiments:
	OPENBLAS_NUM_THREADS=1 python code/experiments.py
