PYTHON ?= $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; else echo python3; fi)
FONTBAKERY ?= $(shell if [ -x .venv/bin/fontbakery ]; then echo .venv/bin/fontbakery; else echo fontbakery; fi)

.PHONY: build test stage-googlefonts test-googlefonts test-googlefonts-local test-universal

build:
	$(PYTHON) tools/build_distribution_fonts.py

test: test-universal test-googlefonts
	$(PYTHON) tools/check_release.py

stage-googlefonts:
	$(PYTHON) -c "import sys; sys.path.insert(0, 'tools'); from build_distribution_fonts import stage_googlefonts; stage_googlefonts()"

test-googlefonts: stage-googlefonts
	$(FONTBAKERY) check-googlefonts --skip-network build/googlefonts/squarebotsans/*.ttf

test-googlefonts-local: stage-googlefonts
	$(FONTBAKERY) check-googlefonts --skip-network -x googlefonts/family_name_compliance build/googlefonts/squarebotsans/*.ttf

test-universal:
	$(FONTBAKERY) check-universal --skip-network fonts/otf/SquareBotSans-*.otf
	$(FONTBAKERY) check-universal --skip-network fonts/otf/SquareBotSansCondensed-*.otf
	$(FONTBAKERY) check-universal --skip-network fonts/otf/SquareBotSansExpanded-*.otf
	$(FONTBAKERY) check-opentype --skip-network 'fonts/variable/SquareBotSans[ital,wdth,wght].ttf'
