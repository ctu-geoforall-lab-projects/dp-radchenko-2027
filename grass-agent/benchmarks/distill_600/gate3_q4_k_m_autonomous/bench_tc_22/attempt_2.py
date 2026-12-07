from grass.tools import Tools

tools = Tools()

# The task refers to "named road features", which is not a specific layer in the
# available vector maps. The closest match is the 'streets' vector map, which
# contains both major and minor roads (major roads are tagged with "name").
#
# streets@PERMANENT: 10567 features; 3 attribute columns (cat,name,type)
tools.v_extract(
    input="streets",
    type="line",
    output="bench_named_roads",
    where="name is not null",
)
