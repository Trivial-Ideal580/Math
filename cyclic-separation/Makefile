.PHONY: papers lean certificate sources clean
papers:
	cd paper && xelatex -halt-on-error -interaction=nonstopmode cyclic-separation-en.tex
	cd paper && xelatex -halt-on-error -interaction=nonstopmode cyclic-separation-en.tex
	cd paper && xelatex -halt-on-error -interaction=nonstopmode cyclic-separation-zh.tex
	cd paper && xelatex -halt-on-error -interaction=nonstopmode cyclic-separation-zh.tex
lean:
	cd lean && lake build
certificate:
	python3 scripts/threshold_certificate.py
sources:
	python3 scripts/check_sources.py
clean:
	rm -f paper/*.aux paper/*.log paper/*.out paper/*.toc paper/*.fls paper/*.fdb_latexmk

