from grass.tools import Tools
tools = Tools()

# Calculate shortest paths between schools (from) and hospitals (to) on the road network
tools.v_net_distance(
    input="roadsmajor",
    output="school_hosp_paths",
    from_layer="1",
    from_cats=None,
    to_layer="1",
    to_type="point",
    arc_layer="1",
    overwrite=True
)

# Calculate distances between nearest hospital for each school using v.net.distance
tools.v_net_distance(
    input="school_hosp_paths",
    output="bench_schools_distance",
    from_layer="2",
    to_layer="3",
    arc_layer="1",
    overwrite=True
)
