# LandChange Carbon Intelligence

**Multi-Temporal Rule-Based LULC Change Detection, Carbon Stock Loss Modelling, Future Land-Change Risk Prediction, and REDD+/Sustainable Land-Use Decision Support System**

This is a reproducible, CLI-first geospatial Python project for the Akure peri-urban zone of Ondo State, southwest Nigeria. It is designed to classify land cover from multi-temporal satellite imagery, detect land-cover transitions, estimate carbon stock loss, identify spatial hotspots and drivers, predict future deforestation and built-up expansion risk, and produce decision-support maps for REDD+, reforestation, and sustainable land-use control.

The workflow uses the epochs `2002`, `2015`, and `2025` consistently across imagery preparation, index generation, rule-based classification, change detection, carbon accounting, modelling, and reporting. The study area is configurable in `config/study_area.yml` and can be replaced later with a Shapefile, GeoPackage, or GeoJSON boundary.

## Environment Rule

Do not create a new environment for this project. Run scripts later inside your existing `gis_env` environment. `requirements.txt` and `environment.yml` are documentation files only and should not be used to install packages unless you explicitly decide to.

## Real-World Problem

Akure's peri-urban frontier intersects Akure South, Akure North, Ifedore, and Idanre LGAs. Agricultural expansion, settlement growth, road pressure, and forest conversion can reduce ecosystem carbon stocks and fragment conservation landscapes. This project turns satellite imagery and spatial data into evidence about where change occurred, where future pressure is likely, and where land-use intervention could matter most.

## Research Questions

1. How did LULC change in Akure peri-urban area between 2002, 2015, and 2025?
2. Which transitions dominate: Forest to Cropland, Forest to Built-up, Cropland to Built-up, Wetland conversion, and Vegetation to Bare land?
3. How much carbon stock was lost in Mg C and CO2-equivalent?
4. Where are statistically significant deforestation and carbon-loss hotspots?
5. Which spatial drivers explain observed change patterns?
6. Where are future deforestation and built-up expansion risks highest?
7. Which zones should be prioritised for REDD+, reforestation, and land-use control?

## Methodology

The core LULC method is rule-based classification, not supervised or unsupervised classification. The workflow generates NDVI, EVI, NBR, NDWI, MNDWI, NDBI, BSI, and SAVI, then applies configurable threshold rules from `config/rule_based_classification.yml`.

Class hierarchy is Water, Wetland, Built-up, Bare land, Forest, Cropland, and Unclassified. This priority order resolves overlapping rule matches. Machine learning is reserved for future risk prediction, scenario modelling, and related probability surfaces.

## Folder Structure

`config/` stores YAML settings for study area, class schema, thresholds, carbon coefficients, models, scenarios, and data sources. `data/raw/` is for source datasets, `data/interim/` for harmonised intermediate products, and `data/processed/` for analysis-ready maps and tables. `src/` holds reusable modules, `scripts/` holds safe CLI entrypoints, `notebooks/` holds learning and validation notebooks, `outputs/` holds maps/tables/reports/layout assets, and `app/` contains the Streamlit dashboard structure.

## Dataset Sourcing

Expected inputs include a study-area boundary, Landsat/Sentinel imagery or exported composites, roads, settlements, DEM, population density, protected areas, and optional rainfall. Place raw data under `data/raw/`. Do not download real data through the scaffold unless you explicitly choose to later.

## Manual Execution

Activate your existing environment in your own terminal, then run individual scripts:

```powershell
conda activate gis_env
python scripts/03_generate_indices.py --config config/project_config.yml
python scripts/04_rule_based_lulc_classification.py --config config/project_config.yml
```

The full intended order is `01_download_gee_data.py`, `02_preprocess_imagery.py`, `03_generate_indices.py`, `04_rule_based_lulc_classification.py`, `05_accuracy_assessment.py`, `06_change_detection.py`, `07_estimate_carbon.py`, `08_run_hotspot_analysis.py`, `09_prepare_driver_layers.py`, `10_run_driver_analysis.py`, `11_train_future_risk_models.py`, `12_run_scenario_modelling.py`, `13_generate_priority_maps.py`, and `14_generate_outputs.py`.

## Expected Outputs

The completed workflow will produce LULC maps for 2002, 2015, and 2025; change maps for 2002-2015, 2015-2025, and 2002-2025; transition matrices; forest loss and built-up expansion maps; carbon stock and carbon loss maps; hotspot outputs; future deforestation and built-up risk maps; REDD+ priority maps; reforestation priority maps; sustainable land-use control maps; Streamlit-ready dashboard outputs; and ArcGIS Pro/QGIS-ready map products.

## Troubleshooting

Missing boundary or imagery messages are intentional guardrails. Update YAML paths and supply the expected files before running heavy steps. Landsat 7 SLC-off gaps must be handled carefully during compositing. CRS and raster alignment should be checked before area, distance, transition, and carbon calculations.

## Limitations

Rule-based thresholds vary seasonally and spatially. Mixed peri-urban pixels can reduce classification accuracy. Carbon coefficients are approximate unless replaced with local biomass and soil carbon data. Prediction maps are probability surfaces, not guaranteed futures. REDD+ priority maps are decision-support tools, not policy decisions.

## Portfolio Tips

Present the project as a decision-support system. Show the methodology flow, epoch LULC maps, transition matrix, carbon loss summary, hotspot map, risk map, and three priority maps. Separate observed change from modelled future risk and document every dataset version and assumption.
