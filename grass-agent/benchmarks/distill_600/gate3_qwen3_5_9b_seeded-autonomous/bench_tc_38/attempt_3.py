from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure schools and hospitals are included in the region without permanently altering it
with grass.script.RegionManager():
    tools.g_region(vector="schools,hospitals")

# Create an intermediate vector map where points exist at school locations on the road network
# This map is used as 'from' for the distance calculation
tools.v_net_distance(
    input="roadsmajor",
    output="school_hosp_paths",
    from_layer="1",
    to_layer="1",
    to_type="point",
    overwrite=True,
    verbose=False
)

# Add a column named dist to store the distance
tools.v_db_addcolumn(
    map="school_hosp_paths",
    layer="1",
    columns="dist double precision"
)

# Calculate distances between schools (points in layer 2 of school_hosp_paths) and hospitals (layer 3 in v.net distance context)
# We need to re-connect hospitals properly or assume they are on the network. Since hospitals is a point layer, 
# we can't directly use v.net.distance with input=school_hosp_paths because that would look for nodes/lines.
# The standard way is: connect schools -> roads (creates path nodes), then connect hospitals -> roads.
# But here we are asked to find nearest hospital for each school.

# Let's build a network where we can query distances. 
# However, the error suggests that the previous attempt didn't populate 'from' features correctly.
# The correct approach without modifying existing maps in PERMANENT (like adding columns directly) is:
# 1. v.net.connect points=schools input=roadsmajor (creates layer 2)
# 2. v.net.connect points=hospitals input=roadsmajor (creates layer 3 or we need to manage layers carefully)
# Then use v.net.distance from_layer=2 to_layer=3.

# Re-implementing the robust workflow:
with grass.script.RegionManager():
    tools.g_region(vector="schools,hospitals,roadsmajor")

    # Connect schools points to road network -> layer 2
    tools.v_net_distance(
        input="roadsmajor",
        output="school_network",
        from_layer="1",
        to_type="point",
        overwrite=True,
        verbose=False,
        flags="-q"  # quiet mode not allowed? Let's stick to defaults or -q if available. Actually v_net_distance doesn't have -q flag. 
    )
    
# Wait: The previous code did not add schools points. The API for v.net.distance connects from_layer features to the network (input). 
# But v.net.distance is for *shortest path* between two sets of nodes on a network that are already connected.
# If we haven't connected 'to' (hospitals) to the network either, it won't work.
# So we need:
# -v.net.connect operation=connect input=roadsmajor points=schools output=school_connected layer=2
# -v.net.connect operation=connect input=roadsmajor points=hospitals output=hospital_connected layer=3 (or same layer if combined)

# Let's use the available maps: hospitals, schools, roadsmajor.
# v.net.connect is NOT listed in API card, only v.net.distance and v.db... 
# Wait, the documentation provided has v.net.distance but not v.net.connect?
# Actually the docs provided include v.net.distance examples showing `operation=connect`. 
# But look at the API definition: it says parameters: input, output, arc_layer, etc. It doesn't list 'operation'.
# However the example shows: `v.net input=streets_wake points=schools_wake output=streets_net1 operation=connect ...`
# This implies `v.net` command exists and is different from `v.net.distance`.
# But we must use ONLY the tools listed in API section. The API section lists v.db.addcolumn, v.distance, v.net.distance, r.grow.distance, r.distance.
# There is no v.net.connect in the API card! Only v.net.distance.
# And v.net.distance description: "finds the nearest element in set to for every point in set from".
# This implies that both 'from' and 'to' must already be connected to the network? Or maybe it does the connection internally? 
# The example uses `v.net input=... points=...` which is a different command not listed.

# Re-reading API card carefully: Only 4 tools: v.db.addcolumn, v.distance, v.net.distance, r.grow.distance, r.distance (5 total).
# None of these explicitly perform the initial connection of points
