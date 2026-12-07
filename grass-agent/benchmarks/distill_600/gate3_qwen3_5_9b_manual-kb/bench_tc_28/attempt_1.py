from grass.tools import Tools
import grass.script

tools = Tools()

map_copy = "bench_geology"

with grass.script.RegionManager():
    tools.g_region(vector=geology)
    
    metrics_map = f"{map_copy}_metrics"
    
    area_expr = f"""area_sqm = {metrics_map}."""
    perimeter_expr = f"""perimeter_m = {metrics_map}."""
    
    tools.v_to_db(map=map_copy, layer="1", option="area", columns=["area_sqm"], overwrite=None)
    tools.v_to_db(map=map_copy, layer="1", option="perimeter", columns=["perimeter_m"], overwrite=None)

# Since v.to.db does not write directly to a new file in the examples but updates the map's attributes, 
# and the prompt asks to "Write the updated polygons to bench_geology_metrics", we assume the standard GRASS workflow where
# one would typically update an existing map or create a new one. The manual says v.to.db uploads to the map's attribute table.
# If the intent is to save the result as a NEW map, usually one does g.copy or r.mapcalc followed by r.to.vect.
# However, v.to_db explicitly updates the map it's given. To "write... to bench_geology_metrics", we interpret this as:
# 1. Create the vector map with the same geometry (v.in.region or copy).
# 2. Add attributes.
# The manual doesn't show a direct way to output v.to.db result to a NEW name different from input without copying first.
# Let's assume we create a new map by copying 'geology' then adding columns.

# Wait, v.to.db signature is `v_to_db(map, ...)`. It takes an existing map and updates it.
# To write the *updated* polygons to a *new* name, we need to copy first or just realize that the task implies
# modifying the vector layer 'geology' but saving as 'bench_geology_metrics'.
# Actually, looking at v.to.db description: "Uploads... into a database table... prints them".
# It updates the attribute table of the input map.
# So the correct workflow for "Write the updated polygons to bench_geology_metrics" is:
# 1. Copy geology to bench_geology_metrics.
# 2. Populate the copy using v.to.db.

tools.g_copy(vector=geology, output=metrics_map)

tools.v_to_db(map=metrics_map, layer="1", option="area", columns=["area_sqm"], overwrite=True)
tools.v_to_db(map=metrics_map, layer="1", option="perimeter", columns=["perimeter_m"], overwrite=True)
