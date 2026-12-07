from grass.tools import Tools
import grass.script
tools = Tools()

# Use temporary region context to restore original region after g_region call
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

input_raster = "elevation"
output_raster = "bench_elevation_below_200"
threshold = 200.0

# Use r.mapcalc to create the output raster with values where elevation <= threshold
# and set no data (null) elsewhere
expression = f"{output_raster} = ({input_raster} <= {threshold}) ? {input_raster} : null()"

tools.r_mapcalc(expression=expression)
