from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster='elevation')
    tools.r_slope_aspect(input='elevation', map='bench_steep_slope', unit='degrees')
    tools.r_reclass(input='bench_steep_slope', output='bench_steep_shaded', expression="if (bench_steep_slope > 15) then bench_steep_slope else null")
    tools.v_from_3d(input=['bench_steep_shaded'], x='x', y='y', z='bench_steep_shaded', overlay='bench_steep', type='polygon')
