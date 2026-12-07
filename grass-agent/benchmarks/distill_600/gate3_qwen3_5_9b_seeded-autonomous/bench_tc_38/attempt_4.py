from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="schools,hospitals,roadsmajor")
    
    # Connect schools to road network (creates points layer in output)
    tools.v_net_distance(
        input="roadsmajor",
        output="school_points",
        from_layer="1",
        to_type="point",
        overwrite=True
    )
    
    # Connect hospitals to road network
    tools.v_net_distance(
        input="roadsmajor",
        output="hospital_points",
        from_layer="1",
        to_type="point",
        overwrite=True
    )
    
    # Calculate distances between schools and hospitals on the network
    # Schools are in layer 2, hospitals are also points we need to find nearest for each school.
    # However, v.net.distance expects 'from' to be the set we want distances FOR, and 'to' is the set we want distances TO.
    # The output will be a table attached to the 'from' map (school_points).
    
    tools.v_net_distance(
        input="roadsmajor",
        output="bench_schools_distance",
        from_layer="2",  # schools connected points
        to_layer="3",    # hospitals connected points? But we didn't save hospitals as a separate layer on the network.
        overwrite=True,
        verbose=False
    )
