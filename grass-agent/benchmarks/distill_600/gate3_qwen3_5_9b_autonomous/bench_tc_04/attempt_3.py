from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(region='boundary_region@PERMANENT')
    
    tools.v_to_rast(input='boundary_region@PERMANENT', output='bench_region_raster', type='area', use='cat')
