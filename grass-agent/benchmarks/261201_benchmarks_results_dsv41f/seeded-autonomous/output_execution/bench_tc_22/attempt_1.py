from grass.tools import Tools

tools = Tools()

# "Named road features" are taken from the roadsmajor vector map (the listed
# road network layer that carries an explicit ROAD_NAME attribute; streets is
# the other listed road layer but uses STNAME instead).
# Extract only features whose ROAD_NAME is populated (non-NULL, non-empty).
tools.v_extract(
    input="roadsmajor",
    type="line",
    where="ROAD_NAME IS NOT NULL AND ROAD_NAME <> ''",
    output="bench_named_roads",
    overwrite=True,
)
