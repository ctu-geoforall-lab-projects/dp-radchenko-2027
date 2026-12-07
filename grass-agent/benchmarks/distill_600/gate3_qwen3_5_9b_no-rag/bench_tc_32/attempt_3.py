from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster='elevation')
    tools.r_slope_aspect(elevation='elevation', slope='bench_steep_slope', aspect='bench_steep_aspect', unit='degrees')
    tools.v_buffer(map1='bench_steep_shaded', map2='bench_steep', width=5, layer=0, output="bench_3d", type='polygon')
