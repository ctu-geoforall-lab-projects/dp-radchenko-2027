from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="roadsmajor",
    where="road_name IS NOT NULL AND road_name != ''",
    output="bench_named_roads"
)
