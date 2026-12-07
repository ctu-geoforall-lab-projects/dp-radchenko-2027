from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(raster="elevation")
    output_map = "bench_geology_elevation"
    stats_result = tools.v_zonality(where="@ELEVATION", input="geology", map=output_map, percent="no", type="mean", resampling="none")
    if not stats_result:
        print("Error creating mean elevation per geology polygon.")
