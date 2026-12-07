from grass.tools import Tools
tools = Tools()

# Create a lake raster map with water level 150
tools.r_lake(elevation="elevation", water_level=150, lake="bench_lakes", coordinates="635000,216500")

# Create a binary raster mask with 1 for lake cells and 0 elsewhere
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(bench_lakes), 0, 1)")
