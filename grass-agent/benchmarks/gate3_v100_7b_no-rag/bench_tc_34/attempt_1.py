from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(region='boundary_region')

tools.v_to_rast(input='geology', output='geology_rast', use='cat')

tools.r_stats(input='elevation', raster='geology_rast', method='mean', output='bench_geology_elevation')
