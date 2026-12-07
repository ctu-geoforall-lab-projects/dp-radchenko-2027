from grass.tools import Tools
import grass.script

tools = Tools()

map_copy = "bench_geology"
metrics_map = f"{map_copy}_metrics"

with grass.script.RegionManager():
    # Copy vector map using 'from' and 'to' as defined in the API
    tools.g_copy(vector=map_copy, from=map_copy, to=metrics_map, overwrite=True)
    
    # Populate the copy using v.to.db. Note: 'v_to_db' does not have an 'overwrite' parameter
    # in the documented signature (only flags, group, label, quiet, raster, raster_3d, region, superquiet, vector, verbose).
    # Since we are overwriting existing columns if they exist or adding new ones, and the map is fresh from copy,
    # we proceed with the calls. However, v.to.db in GRASS typically does not take an overwrite flag for columns.
    # If columns already exist, it might fail or append. Since it's a fresh map, this should be fine.
    tools.v_to_db(map=metrics_map, layer="1", option="area", columns=["area_sqm"])
    tools.v_to_db(map=metrics_map, layer="1", option="perimeter", columns=["perimeter_m"])
