from grass.tools import Tools
tools = Tools()

# Use g.region to define region based on elevation map
tools.g_region(raster="elevation")

# Run r.watershed to get drainage direction
drainage = tools.r_watershed(
    elevation="elevation",
    flags="-s",  # Force single flow direction for compatibility with r.water.outlet
    overwrite=True
)

# Run r.water.outlet to delineate basin
basin = tools.r_water_outlet(
    input=drainage,
    output="bench_basin",
    coordinates="640000,220000"
)
