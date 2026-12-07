from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.v_surf_rst(
        input="elev_points",
        output="bench_interpolated_elevation",
        tension=40.,
        smooth=0.1
    )
