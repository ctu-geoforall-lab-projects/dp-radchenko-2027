from grass.tools import Tools
import grass.script

tools = Tools()

map_copy = "bench_geology"
with grass.script.RegionManager():
    metrics_map = f"{map_copy}_metrics"
    
    # Copy vector map without specifying the invalid 'output' parameter; 
    # g.copy handles creating a new map in the current mapset if 'to' differs from 'from'.
    tools.g_copy(vector=geology, to=metrics_map, overwrite=True)
    
    # Populate the copy using v.to.db
    tools.v_to_db(map=metrics_map, layer="1", option="area", columns=["area_sqm"], overwrite=True)
    tools.v_to_db(map=metrics_map, layer="1", option="perimeter", columns=["perimeter_m"], overwrite=True)
