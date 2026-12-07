from grass.tools import Tools

tools = Tools()

# The firestations vector map (71 points) is the input.
# v.voronoi limits the tessellation to the current computational region,
# so temporarily expand the region around the firestation points.
import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="firestations", grow=1)

    tools.v_voronoi(
        input="firestations",
        output="distill_firestations_voronoi_zones",
        smoothness=0.25,
        thin=-1,
    )
