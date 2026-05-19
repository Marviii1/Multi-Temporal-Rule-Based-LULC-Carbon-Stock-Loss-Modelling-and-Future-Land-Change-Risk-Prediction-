# Execution Guide

Run scripts manually from the repository root after activating your existing `gis_env` environment. Do not create a new environment unless you explicitly choose to.

Each script accepts:

```bash
--config config/project_config.yml
```

Scripts are designed to stop gracefully when required input files are missing.

Suggested manual sequence:

```bash
python scripts/01_download_gee_data.py --config config/project_config.yml
python scripts/02_preprocess_imagery.py --config config/project_config.yml
python scripts/03_generate_indices.py --config config/project_config.yml
python scripts/04_rule_based_lulc_classification.py --config config/project_config.yml
python scripts/05_accuracy_assessment.py --config config/project_config.yml
python scripts/06_change_detection.py --config config/project_config.yml
python scripts/07_estimate_carbon.py --config config/project_config.yml
python scripts/08_run_hotspot_analysis.py --config config/project_config.yml
python scripts/09_prepare_driver_layers.py --config config/project_config.yml
python scripts/10_run_driver_analysis.py --config config/project_config.yml
python scripts/11_train_future_risk_models.py --config config/project_config.yml
python scripts/12_run_scenario_modelling.py --config config/project_config.yml
python scripts/13_generate_priority_maps.py --config config/project_config.yml
python scripts/14_generate_outputs.py --config config/project_config.yml
```

Run the dashboard after outputs exist:

```bash
streamlit run app/streamlit_app.py
```
