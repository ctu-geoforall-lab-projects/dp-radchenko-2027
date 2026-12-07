from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(region=None, vector='boundary_region@PERMANENT')
    tools.v_to_rast(input='boundary_region@PERMANENT', output='bench_region_raster', type='boundary', use='cat')
