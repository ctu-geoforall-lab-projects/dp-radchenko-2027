from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

tools.v_clean(input="roadsmajor", layer="-1", type="line", output="bench_roads_clean", tool=["break", "snap", "rmdupl"], threshold=[0, 1, 0], overwrite=True)

tools.v_clean(input="bench_roads_clean", layer="-1", type="line", output="bench_roads_check", tool=["break", "snap", "rmdupl"], threshold=[0, 1, 0], overwrite=True)

tools.v_net_connectivity(input="bench_roads_check", arc_layer="1", node_layer="2", output="bench_roads_final", overwrite=True)
