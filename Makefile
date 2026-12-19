# Lilliputian Compact: rerun the analyses, figures and paper build.
# Run from the repository root. See README.md for what each step prints.
PY ?= python3
OUT ?= build-output

.PHONY: all check study1 study2 figures paper verify clean

all: check verify

check: study1 study2

# Study 1: 384 contract versions. Rebuilds the code matrix, the per-document recount
# and the second-model agreement figures.
study1:
	cd study1-contracts/population && $(PY) merge.py | tail -1 \
	  && cmp codes_first.json codes_first.expected.json && echo "codes_first.json matches codes_first.expected.json" \
	  && $(PY) analyze.py > /dev/null \
	  && $(PY) -I google_recount.py pop.pkl ../second-model/codex_codes.csv | tail -12
	cd study1-contracts/agreement && $(PY) agree.py > /dev/null && $(PY) tot.py | sed -n 1p

# Study 2: the step model behind Figure 3 and Tables C1 to C5. The CSVs it rewrites
# should come out byte-identical (git status stays clean).
study2:
	cd study2-model && $(PY) suit_fix_check.py && $(PY) voluntary_compliance.py && $(PY) equal_reach_d2.py | tail -4 \
	  && $(PY) sensitivity_c4.py > /dev/null && $(PY) sensitivity_oneway.py > /dev/null
	cd study2-model/term_e_check && $(PY) rescore_term_e_check.py > /dev/null
	git checkout -- study2-model/fig_two.png 2>/dev/null || true
	@git status --short study2-model | grep -v '^??' && echo "WARNING: Study 2 outputs changed" || echo "Study 2 outputs unchanged"

# Redraw the data figures into paper/figures (overwrites them).
figures: study1
	$(PY) figures-src/fig_table2.py > /dev/null
	$(PY) figures-src/fig4_over_time_v2.py > /dev/null
	$(PY) figures-src/table3_consumer_halt.py > /dev/null
	cd study2-model && $(PY) fig_side.py && cp fig_side.png ../paper/figures/fig5_two_panel.png && git checkout -- fig_side.png 2>/dev/null || true

# Rebuild the paper's .docx and .pdf in paper/ (overwrites them).
paper:
	bash paper/build/build.sh

# Rebuild figures and paper into $(OUT)/ and compare them with the committed files.
verify: study1
	rm -rf $(OUT) && mkdir -p $(OUT)/figures
	FIG_OUT=$(CURDIR)/$(OUT)/figures $(PY) figures-src/fig_table2.py > /dev/null
	FIG_OUT=$(CURDIR)/$(OUT)/figures $(PY) figures-src/fig4_over_time_v2.py > /dev/null
	FIG_OUT=$(CURDIR)/$(OUT)/figures $(PY) figures-src/table3_consumer_halt.py > /dev/null
	cd study2-model && $(PY) fig_side.py && mv fig_side.png ../$(OUT)/figures/fig5_two_panel.png && git checkout -- fig_side.png 2>/dev/null || true
	bash paper/build/build.sh $(OUT) > /dev/null
	$(PY) tools/compare.py paper $(OUT)

clean:
	rm -rf $(OUT) study1-contracts/population/codes_first.json
	find . -name '*.pkl' -delete; find . -name __pycache__ -prune -exec rm -rf {} +
