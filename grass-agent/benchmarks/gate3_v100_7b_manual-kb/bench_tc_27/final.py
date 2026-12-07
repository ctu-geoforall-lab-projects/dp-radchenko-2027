from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(east=650000, west=630000, north=230000, south=210000, flags='p')

tools.r_watershed(elevation='elevation', accumulation='accumulation', drainage='drainage', basin='basin', stream='stream')
tools.r_water_outlet(input='drainage', output='bench_basin', coordinates='640000,220000')
