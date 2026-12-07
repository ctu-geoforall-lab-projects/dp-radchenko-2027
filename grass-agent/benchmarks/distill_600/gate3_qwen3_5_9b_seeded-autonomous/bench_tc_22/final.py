from grass.tools import Tools
tools = Tools()

# Step 1: Extract named roads from the road network (roadsmajor) where ROAD_NAME is not NULL/empty
# We use v.extract with where clause to select features that have a name in ROAD_NAME column
output = "bench_named_roads"
input_ = "roadsmajor"
where = "ROAD_NAME IS NOT NULL AND ROAD_NAME != ''"

tools.v_extract(input=input_, output=output, where=where, type="line")
