from grass.tools import Tools
import grass.script as gs

tools = Tools()
gs.initgrass()

output_map = "bench_geology_metrics"

# Ensure output map exists by copying 'geology' if it doesn't exist (v.copy is standard)
try:
    tools.v_copy(map="geology", copy_map=output_map, overwrite=True)
except AttributeError:
    # Fallback to gis.command if v_copy is not exposed in this API version
    gs.gis_command("v.copy", map="geology", output=output_map, overwrite="YES")

# Populate attributes. Units must be one of: miles, feet, meters, kilometers, acres, hectares, radians, degrees.
# For areas, the unit is squared (e.g., m2). v.to.db uses simple unit names for area calculations in GRASS 8+.
# We pass 'meters' and let the system calculate square units internally if required, but strict doc says units list doesn't have 'square meters'.
# So we must use 'meters' or omit units (default is meters). However, manual card says: "Measures of lengths and areas are always reported in meters".
# It implies the value is returned in meters, so for area it's square meters by default if unit='meters'?
# Actually, looking at examples: "unit=h" gives hectares. If we want square meters, we likely need to leave units out (defaults to meters which for area becomes sq meters) or use 'meters'.
# The error says 'square meters' is invalid. So we use the unit string 'meters'. Note: for lines 'meters' means linear meters. For areas it will be square meters.

tools.v_to_db(map=output_map, layer="1", type="centroid", option="area", columns="area_sqm", units="meters")
tools.v_to_db(map=output_map, layer="1", type="centroid", option="perimeter", columns="perimeter_m", units="meters")
