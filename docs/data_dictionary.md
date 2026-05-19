# Data Dictionary

## LULC Classes

The harmonised classes are Forest, Cropland, Built-up, Bare land, Wetland, and Water. See `config/lulc_schema.yml` for class IDs, display names, colours, carbon coefficient keys, class flags, priority order, and major transitions.

## Spectral Indices

Rule-based classification uses NDVI, EVI, NBR, NDWI, MNDWI, NDBI, BSI, and SAVI. Band order for exported index rasters is defined in `config/rule_based_classification.yml`.

## Carbon Units

Carbon density values are documented in Mg C per hectare. CO2-equivalent uses the 44/12 molecular conversion factor.
