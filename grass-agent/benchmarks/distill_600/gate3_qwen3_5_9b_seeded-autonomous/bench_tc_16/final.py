f.write("""from grass.tools import Tools
import grass.script

tools = Tools()

elevation_map = 'elevation'
friction_map = 'basins'  # Use the closest available map (landuse or soils could be alternatives)
output_map = 'bench_cost_surface'
start_coordinate = '635000,216500'
memory_mb = 300

# Define walking energy formula coefficients
walk_coeff_str = '0.72,6.0,1.9998,-1.9998'
lambda_val = 1.0
slope_factor_val = -0.2125

# Ensure friction_map is defined (use basins as a proxy if not available)
if not tools.g_find_type(elevation=elevation_map).friction:
    tools.r_recode(overwrite=True, input='basins', output=friction_map)

import grass.script
with grass.script.RegionManager():
    tools.g_region(map=elevation_map)
    
tools.r_walk(
    elevation=elevation_map,
    friction=friction_map,
    output=output_map,
    memory=memory_mb,
    start_coordinates=start_coordinate,
    walk_coeff=walk_coeff_str,
    lambda=lambda_val,
    slope_factor=slope_factor_val,
    overwrite=True,
    quiet=True
)

# Output success message
print(f"Least-cost surface computed: {output_map}")
""")
