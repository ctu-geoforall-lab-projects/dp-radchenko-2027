from grass.tools import Tools

tools = Tools()

# The task asks for "named" roads, which are stored in the 'name' attribute of
# the roadsmajor vector map. The v.extract tool can be used to copy only those
# features with a non-null/empty name value into the new bench_named_roads map.
tools.v_extract(
    input="roadsmajor",
    type="line",
    where="name is not null and name != ''",
    output="bench_named_roads",
)
