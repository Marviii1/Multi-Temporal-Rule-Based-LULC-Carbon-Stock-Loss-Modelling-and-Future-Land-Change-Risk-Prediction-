"""Analysis grid construction and aggregation."""

from __future__ import annotations


def build_analysis_grid(boundary_gdf, cell_size: float):
    """Build a square analysis grid covering a boundary GeoDataFrame."""
    import geopandas as gpd
    from shapely.geometry import box

    minx, miny, maxx, maxy = boundary_gdf.total_bounds
    cells = []
    x = minx
    while x < maxx:
        y = miny
        while y < maxy:
            cells.append(box(x, y, min(x + cell_size, maxx), min(y + cell_size, maxy)))
            y += cell_size
        x += cell_size
    grid = gpd.GeoDataFrame({"grid_id": range(len(cells))}, geometry=cells, crs=boundary_gdf.crs)
    return gpd.overlay(grid, boundary_gdf[["geometry"]], how="intersection")


def aggregate_raster_values_to_grid(grid_gdf, raster_path: str, statistic: str = "mean"):
    """Aggregate raster values to grid cells when rasterstats is available."""
    try:
        from rasterstats import zonal_stats
    except ImportError:
        return None
    stats = zonal_stats(grid_gdf, raster_path, stats=[statistic], geojson_out=False)
    grid = grid_gdf.copy()
    grid[statistic] = [item.get(statistic) for item in stats]
    return grid
