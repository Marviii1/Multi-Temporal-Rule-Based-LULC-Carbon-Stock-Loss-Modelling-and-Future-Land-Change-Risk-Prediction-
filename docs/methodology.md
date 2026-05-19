# Chapter 3: Methodology

## 3.1 Research Design

This study uses a reproducible geospatial research design to assess land-cover transformation, carbon stock loss, spatial clustering, land-change drivers, future risk, and intervention priorities. The workflow is CLI-first and configuration-driven. It focuses on rule-based LULC classification for the 2002, 2015, and 2025 epochs, followed by post-classification change detection, carbon accounting, hotspot analysis, driver analysis, risk prediction, scenario modelling, and decision-support mapping.

## 3.2 Study Area Description

The study area is the Akure peri-urban zone in Ondo State, southwest Nigeria, intersecting Akure South, Akure North, Ifedore, and Idanre LGAs. The area represents a forest-agriculture-settlement frontier where urban expansion, road access, cropland growth, and forest conversion can affect carbon stocks and ecological connectivity. The boundary is not hard-coded; it is configured in `config/study_area.yml` and may be supplied as a Shapefile, GeoPackage, or GeoJSON.

## 3.3 Data Sources

Primary satellite inputs are Landsat and/or Sentinel imagery for 2002, 2015, and 2025. Ancillary datasets may include roads, settlements, DEM/elevation, slope, population density, protected areas, forest reference layers, and rainfall where available. Each dataset should be documented by provider, acquisition period, spatial resolution, CRS, licence, and preprocessing actions in the project metadata and reports.

## 3.4 Image Preprocessing

Imagery should be converted to analysis-ready reflectance products where possible. Preprocessing includes cloud and shadow masking, clipping to the study boundary, reprojection to the target projected CRS, seasonal compositing, raster alignment, band harmonisation, NoData handling, and quality checks. Landsat 7 SLC-off gaps must be handled carefully through compositing, gap-filling, or sensor substitution.

## 3.5 Spectral Indices

The workflow generates NDVI, EVI, NBR, NDWI, MNDWI, NDBI, BSI, and SAVI. These indices support spectral separation of Forest, Cropland, Built-up, Bare land, Wetland, and Water. Index formulas are implemented in `src/remote_sensing/indices.py`, and generated rasters are expected under `data/interim/indices/`.

## 3.6 Rule-Based Classification Methodology

The main LULC method is spectral-index-derived rule-based classification. The harmonised six-class schema is Forest, Cropland, Built-up, Bare land, Wetland, and Water, with Unclassified retained for pixels that do not satisfy any threshold rule. Rule priority is Water, Wetland, Built-up, Bare land, Forest, Cropland, and Unclassified. This hierarchy resolves overlaps consistently.

Thresholds are configured in `config/rule_based_classification.yml`. Starter rules include MNDWI/NDVI/NDBI for Water, MNDWI and NDVI for Wetland, NDBI/NDVI/MNDWI for Built-up, BSI/NDVI/MNDWI for Bare land, NDVI/NBR/BSI for Forest, and NDVI/BSI/MNDWI for Cropland. The classifier records matched pixels, assigned pixels, conflicts, and unclassified pixels for rule-audit reporting.

## 3.7 Threshold Calibration

Starter thresholds are not final analytical truth. Calibration should compare rule outputs against visual interpretation, high-resolution reference imagery, field knowledge, and independent validation samples. Epoch-specific overrides can be used for sensor differences, phenology, seasonal moisture, atmospheric quality, and local land-cover expression.

## 3.8 Accuracy Assessment

Accuracy assessment should use independent validation samples or careful visual interpretation points. Reports should include a confusion matrix, overall accuracy, producer accuracy, user accuracy, class-specific concerns, and notes about unclassified or mixed pixels. Validation data should be stored separately from any calibration references.

## 3.9 Change Detection

Change detection uses post-classification comparison for 2002-2015, 2015-2025, and 2002-2025. Outputs include transition code rasters, transition matrices, class persistence/gain/loss summaries, forest conversion maps, cropland expansion maps, built-up expansion maps, and major-transition tables for Forest to Cropland, Forest to Built-up, Cropland to Built-up, Wetland to Built-up, Wetland to Cropland, and Vegetation to Bare land.

## 3.10 Carbon Stock Estimation

Carbon stock is estimated by mapping each LULC class to carbon density coefficients in `config/carbon_coefficients.yml`. Pixel-level stock is calculated as carbon density in Mg C per hectare multiplied by pixel area in hectares. Outputs may be summarised by class, epoch, administrative unit, transition type, and priority zone.

## 3.11 Carbon Loss Estimation

Carbon loss is calculated for 2002-2015, 2015-2025, and 2002-2025 by comparing epoch carbon surfaces and retaining positive stock reductions. Loss is reported in Mg C and CO2-equivalent using the 44/12 conversion factor. Transition summaries identify which conversions contribute most to carbon loss.

## 3.12 Hotspot Analysis

Spatial hotspot analysis may include Moran's I for global spatial autocorrelation, LISA for local clusters, and Getis-Ord Gi* for statistically significant hotspots. Inputs should be aggregated to a suitable grid or polygon unit, and results should be interpreted with attention to spatial scale, neighbourhood definition, edge effects, and multiple testing.

## 3.13 Driver Analysis

Driver analysis evaluates relationships between observed land change and explanatory variables such as distance to roads, distance to settlements, distance to built-up areas, distance to forest edge, slope, elevation, population density, protected area proximity, and rainfall if available. Analysis may use interpretable statistical models and spatial diagnostics once sufficient sample data and driver layers exist.

## 3.14 Future Risk Prediction

Future risk prediction is reserved for modelling deforestation risk and built-up expansion risk. Candidate models may include logistic regression and tree-based methods where appropriate, but these are not used as the main LULC classification method. Outputs are probability or risk surfaces, not guaranteed future land-cover maps.

## 3.15 Scenario Modelling

Scenario modelling compares business-as-usual, conservation intervention, and development pressure/road expansion assumptions. Scenario parameters are configured in YAML, documented in reports, and treated as exploratory planning alternatives rather than forecasts with certainty.

## 3.16 Priority Mapping

Decision-support maps are produced through transparent weighted overlay and rule combinations. REDD+ priority zones may emphasise high carbon stock, high deforestation risk, hotspots, and protection gaps. Reforestation priority zones may emphasise carbon loss, degraded or bare land, connectivity, and terrain suitability. Sustainable land-use control priority zones may emphasise built-up expansion risk, cropland pressure, road proximity, and remaining vegetation.

## 3.17 Validation Strategy

Validation should include classification accuracy assessment, transition plausibility checks, comparison with independent datasets where available, carbon coefficient sensitivity analysis, scenario weight sensitivity, risk model metrics, probability calibration, and visual review in GIS. All uncertainty and assumptions should be documented.

## 3.18 Limitations

Rule-based classification thresholds may vary seasonally and spatially. Mixed peri-urban pixels may reduce classification accuracy. Landsat 7 SLC-off gaps must be handled carefully. Carbon coefficients are approximate. Prediction maps are probability surfaces, not guaranteed futures. REDD+ priority maps are decision-support tools, not policy decisions.
