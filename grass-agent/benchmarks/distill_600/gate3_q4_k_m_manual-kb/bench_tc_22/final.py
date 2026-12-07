from grass.tools import Tools

tools = Tools()

# Extract the named road features (type=area) from the major roads network.
# The 'name' attribute is used to identify named roads; areas without a name
# are not extracted (-t flag).
tools.v_extract(
    input="roadsmajor",
    type="area",
    output="bench_named_roads",
    flags="t",
)
