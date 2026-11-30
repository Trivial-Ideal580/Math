.PHONY: papers lean certificate sources numerics verify clean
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
numerics:
	python3 scripts/verify_small.py
# 可复现部分一条命令跑完（Lean 单独用 make lean，首次需要下载 Mathlib）
verify: certificate sources numerics
clean:
	rm -f paper/*.aux paper/*.log paper/*.out paper/*.toc paper/*.fls paper/*.fdb_latexmk
