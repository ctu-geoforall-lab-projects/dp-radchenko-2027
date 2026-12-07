from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.r_cost(
        input="elevation",
        output="bench_cost_surface",
        start_coordinates="635000,216500",
        flags="n"
    )
