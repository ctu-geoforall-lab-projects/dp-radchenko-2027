from grass.tools import Tools
tools = Tools()

# Import points.geojson into a temporary vector map (overwrite any existing copy)
tools.v_import(input="points.geojson", output="bench_point_tmp")

# Extract the point with cat=1 (v.extract f=- matches attribute exactly)
tools.v_extract(
    input="bench_point_tmp",
    type="point",
    where="cat = 1",
    output="bench_point_1",
)

# Create concentric buffer rings from 250 to 2000 meters in 250-meter increments
tools.v_buffer(
    input="bench_point_1",
    type="point",
    distance=[250, 500, 750, 1000, 1250, 1500, 1750, 2000],
    output="bench_point_buffers",
)
