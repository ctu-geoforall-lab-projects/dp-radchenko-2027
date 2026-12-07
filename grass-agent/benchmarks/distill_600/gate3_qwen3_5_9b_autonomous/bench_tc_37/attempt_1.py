from grass.tools import Tools
import grass.script as script
tools = Tools()

# Profile curvature is one of the secondary derivatives computed by r_slope_aspect:
#   slope_curvature, profile_curvature, planar_curvature.
# We need the FCELL output for floating-point curvatures.
with grass.script.RegionManager():
    tools.g_region(raster="elevation@PERMANENT")
    
    # Calculate curvature derivatives; r_slope_aspect writes them to output (if specified)
    result = tools.r_slope_aspect(
        input="elevation",
        unit="degree",
        slope=True,
        aspect=False,  # not needed for curvature alone
        slope_curvature=True,
        profile_curvature=True,
        planar_curvature=False,
        elevation="bench_profile_curvature"
    )
