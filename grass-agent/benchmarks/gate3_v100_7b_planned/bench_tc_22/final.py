from grass.tools import Tools
tools = Tools()

# Select named road features from the road network (inputs: roadsmajor; outputs: named_roads)
tools.v_select(ainput="roadsmajor", binput="roadsmajor", operator="overlap", output="named_roads")
