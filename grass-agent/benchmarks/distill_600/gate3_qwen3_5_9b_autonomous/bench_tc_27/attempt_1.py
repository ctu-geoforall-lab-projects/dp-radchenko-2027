from grass.modules import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_fill_dir(input="elevation", output="elevation_filled", direction="flow_direction")
    tools.r_water_outlet(input="flow_direction", output="bench_basin", coordinates="640000,220000")
