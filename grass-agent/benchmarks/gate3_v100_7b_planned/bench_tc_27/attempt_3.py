from grass.tools import Tools
tools = Tools()

# Temporary region for r.watershed
with grass.script.RegionManager():
    tools.g_region(east=640000, west=640000, north=220000, south=220000)

# Compute drainage direction using r.watershed
drainage = tools.r_watershed(elevation='elevation', output='drainage_direction')

# Delineate the sub-watershed basin using r.water.outlet
tools.r_water_outlet(input='drainage_direction', coordinates="640000,220000", output='bench_basin')
