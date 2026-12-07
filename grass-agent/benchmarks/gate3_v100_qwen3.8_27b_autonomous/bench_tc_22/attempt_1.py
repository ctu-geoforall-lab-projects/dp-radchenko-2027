from grass.tools import Tools
tools = Tools()

# "road network" = streets (full street network with STNAME); keep only named roads
tools.v_extract(
    input="streets",
    where="STNAME IS NOT NULL AND TRIM(STNAME) <> ''",
    type="line",
    output="bench_named_roads",
)
