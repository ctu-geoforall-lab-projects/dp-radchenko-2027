from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    # Voronoi diagrams are limited by the current region, so set it to the
    # extent of the input points before creating the tessellation
    tools.g_region(vector="elev_points")

    # Create Thiessen/Voronoi polygons from the elev_points vector layer
    tools.v_voronoi(
        input="elev_points",
        layer="1",
        output="distill_elev_pts_voronoi_areas",
        overwrite=True,
    )
