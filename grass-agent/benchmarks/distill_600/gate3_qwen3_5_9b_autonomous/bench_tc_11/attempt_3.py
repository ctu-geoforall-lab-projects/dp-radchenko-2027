from grass.tools import Tools
import grass.script
tools = Tools()
input_file = "points.geojson"
output_base = "bench_point_buffers"

with grass.script.RegionManager():
    tools.g_region(region="current")
    
    imported_all = tools.v_import(input=input_file)
    
    # Extract only the point with cat=1 using correct v_select parameters (ainput, operator)
    filtered = tools.v_select(ainput=imported_all, operator="cat=1", flags="-c")
    
    # Create concentric buffer rings: 250 to 2000 meters (inclusive)
    radii = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
    
    ring_list = []
    for r in radii:
        name = f"{output_base}_r{r}"
        buffer_ring = tools.v_buffer(map=filtered, distance=f"{r}", units="meters", output=name)
        ring_list.append(buffer_ring)
        
    # Combine all rings into one vector map
    combined = tools.v_union(*ring_list, output=output_base)
