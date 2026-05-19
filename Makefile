.PHONY: folders test lint run-indices run-classification run-change run-carbon dashboard

PYTHON ?= python
CONFIG ?= config/project_config.yml

folders:
	$(PYTHON) -m src.paths --config $(CONFIG)

test:
	$(PYTHON) -m pytest tests

lint:
	$(PYTHON) -m compileall src scripts app

run-indices:
	$(PYTHON) scripts/03_generate_indices.py --config $(CONFIG)

run-classification:
	$(PYTHON) scripts/04_rule_based_lulc_classification.py --config $(CONFIG)

run-change:
	$(PYTHON) scripts/06_change_detection.py --config $(CONFIG)

run-carbon:
	$(PYTHON) scripts/07_estimate_carbon.py --config $(CONFIG)

dashboard:
	streamlit run app/streamlit_app.py
