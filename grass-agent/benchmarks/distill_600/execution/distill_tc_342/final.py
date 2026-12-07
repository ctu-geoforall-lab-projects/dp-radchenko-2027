from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_extract(
    input="geology",
    type="centroid",
    output="distill_geology_centroid_pts",
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_voronoi(
        input="distill_geology_centroid_pts",
        layer="1",
        output="distill_geology_centroid_voronoi",
    )
