PYTHON ?= $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; else echo python3; fi)
FONTBAKERY ?= $(shell if [ -x .venv/bin/fontbakery ]; then echo .venv/bin/fontbakery; else echo fontbakery; fi)

.PHONY: build test release-checks fontbooks check-fontbooks package stage-googlefonts test-googlefonts test-googlefonts-local test-universal

build:
	$(PYTHON) tools/build_distribution_fonts.py

test: release-checks test-googlefonts

release-checks: test-universal
	$(PYTHON) tools/check_release.py > build/validate-final.txt || { cat build/validate-final.txt; exit 1; }
	tail -n 2 build/validate-final.txt

stage-googlefonts:
	$(PYTHON) -c "import sys; sys.path.insert(0, 'tools'); from build_distribution_fonts import stage_googlefonts; stage_googlefonts()"

test-googlefonts: stage-googlefonts
	$(FONTBAKERY) check-googlefonts --skip-network build/googlefonts/squarebotsans/*.ttf

test-googlefonts-local: stage-googlefonts
	$(FONTBAKERY) check-googlefonts --skip-network -x googlefonts/family_name_compliance build/googlefonts/squarebotsans/*.ttf

# Keep the exact reports used by tools/package_release.py, including failures.
define report
	NO_COLOR=1 $(FONTBAKERY) $(2) --skip-network $(3) > build/$(1).txt 2>&1 || { cat build/$(1).txt; exit 1; }
	cat build/$(1).txt
endef

PUBLIC_TTF = 'fonts/variable/SquareBotSans[ital,wdth,wght].ttf'
test-universal:
	mkdir -p build
	$(call report,universal,check-universal,fonts/otf/SquareBotSans-*.otf)
	$(call report,universalCondensed,check-universal,fonts/otf/SquareBotSansCondensed-*.otf)
	$(call report,universalExpanded,check-universal,fonts/otf/SquareBotSansExpanded-*.otf)
	$(call report,opentype,check-opentype,$(PUBLIC_TTF))

fontbooks:
	$(PYTHON) tools/fontbooks.py --refresh

check-fontbooks:
	$(PYTHON) tools/fontbooks.py --check

package: release-checks
	$(PYTHON) tools/package_release.py
