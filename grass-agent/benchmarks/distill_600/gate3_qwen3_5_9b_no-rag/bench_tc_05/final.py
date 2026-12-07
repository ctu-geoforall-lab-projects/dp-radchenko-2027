from grass.tools import Tools
import grass.script
tools = Tools()

# Use 10m resolution for the analysis to match the contour output requirement
with grass.script.RegionManager():
    tools.g_region(res=10)

# Calculate slope from elevation raster
slope_name = "bench_slope"
tools.r_slope_aspect(map=slope_name, input="elevation", output=None, azimuth=None)

# Generate contour lines at 10-meter intervals
contour_name = "bench_contours"
tools.v_contour(input="elevation", map=contour_name, level="-10", interval=10)
