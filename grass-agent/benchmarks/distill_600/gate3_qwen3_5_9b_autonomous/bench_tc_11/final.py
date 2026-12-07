from grass.tools import Tools
import grass.script
tools = Tools()
input_file = "points.geojson"
output_base = "bench_point_buffers"

with grass.script.RegionManager():
    tools.g_region(project="current")
    
    imported_all = tools.v_import(input=input_file)
    
    # Extract only the point with cat=1
    filtered = tools.v_select(map=imported_all, where="cat=1")
    
    # Create concentric buffer rings: 250 to 2000 meters (inclusive)
    radii = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
    
    ring_list = []
    for r in radii:
        name = f"{output_base}_r{r}"
        buffer_ring = tools.v_buffer(map=filtered, distance=f"{r}", units="meters", output=name)
        ring_list.append(buffer_ring)
        
    # Combine all rings into one vector map (optional if desired, but task implies writing them out; 
    # usually buffers are kept separate or unioned. Since it says "Write the buffered areas to bench_point_buffers", 
    # we assume creating a union or listing them is fine. However, strictly speaking, "bench_point_buffers" is plural-ish contextually or singular map?
    # Usually one expects a single map. Let's union them into a final map named exactly as requested if it implies one file, 
    # OR create individual maps. The prompt says "Write the buffered areas to bench_point_buffers". This phrasing suggests one output map containing all rings.
    
    combined = tools.v_union(*ring_list, output=output_base)
