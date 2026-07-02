.PHONY: help setup data run figures checksums anonymize-check clean

help:
	@echo "Targets:"
	@echo "  setup            install the package + dependencies"
	@echo "  data             download / prepare datasets"
	@echo "  run              run the full benchmark (configs/default.yaml)"
	@echo "  figures          regenerate figures from results/"
	@echo "  checksums        write CHECKSUMS.sha256 over results/ and figures/"
	@echo "  anonymize-check  scan for identity leaks before publishing"
	@echo "  clean            remove build artifacts"

setup:
	python -m pip install -U pip
	python -m pip install -e .
	python -m pip install -r requirements.txt

data:
	python scripts/download_data.py

run:
	python scripts/run_all.py --config configs/default.yaml

figures:
	@echo "Fill scripts/make_figures.py to regenerate figures from results/."

checksums:
	python scripts/make_checksums.py results figures

anonymize-check:
	@bash scripts/anonymize_check.sh

clean:
	rm -rf build dist *.egg-info __pycache__ .pytest_cache
