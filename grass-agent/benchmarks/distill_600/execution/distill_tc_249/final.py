from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_to_vect(input="lakes", output="distill_lakes_vect_polys", type="area", overwrite=True)
    tools.v_buffer(input="distill_lakes_vect_polys", output="distill_lakes_buf_100m_polys", distance=100, type="area", overwrite=True)
