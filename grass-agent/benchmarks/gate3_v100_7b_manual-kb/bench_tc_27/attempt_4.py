from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(east=650000, west=630000, north=230000, south=210000, flags='p')

tools.r_watershed(elevation='elevation', accumulation='accumulation', drainage='drainage', basin='basin', stream='stream')
tools.v_to_rast(input='stream', output='stream_rast', use='val')
tools.r_water_outlet(rain='accumulation', elev='elevation', outlet='640000,220000', basin='bench_basin', stream='stream_rast')
