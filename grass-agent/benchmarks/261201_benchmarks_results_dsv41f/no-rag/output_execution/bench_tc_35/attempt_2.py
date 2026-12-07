from grass.tools import Tools
tools = Tools()

import grass.script

# Determine the attribute column that stores the point elevations.
try:
    columns = list(grass.script.vector.vector_columns("elev_points").keys())
except Exception:
    columns = []
candidates = [name for name in columns if name != "cat"]

kwargs = {
    "input": "elev_points",
    "elevation": "bench_interpolated_elevation",
    "tension": 40,
}
if candidates:
    preferred = ["elev", "elevation", "z", "value", "zvalue"]
    zcolumn = next((name for name in preferred if name in candidates), candidates[0])
    kwargs["zcolumn"] = zcolumn

with grass.script.RegionManager():
    tools.g_region(vector="elev_points", align="elevation")
    tools.v_surf_rst(**kwargs)
