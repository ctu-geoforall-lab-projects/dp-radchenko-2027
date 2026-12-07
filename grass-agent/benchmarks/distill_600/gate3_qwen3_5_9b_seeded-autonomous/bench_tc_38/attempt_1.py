from grass.tools import Tools
import grass.script

tools = Tools()

# Use a temporary computational region that covers both schools and hospitals
with grass.script.RegionManager():
    tools.g_region(vector="schools")

# Calculate shortest paths between schools (from) and hospitals (to) on the road network
tools.v_net_distance(
    input="roadsmajor",
    output="school_hosp_paths",
    from_layer="1",
    from_type="point",
    to_layer="1",
    to_type="point",
    arc_layer="1",
    arc_type="line,boundary"
)

# Calculate distances between nearest hospital for each school using v.net.distance
tools.v_net_distance(
    input="school_hosp_paths",
    output="bench_schools_distance",
    from_layer="1",
    from_type="point",
    to_layer="1",
    to_type="point",
    overwrite=True
)
