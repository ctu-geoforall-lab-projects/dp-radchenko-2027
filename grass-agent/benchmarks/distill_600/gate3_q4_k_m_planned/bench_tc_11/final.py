from grass.tools import Tools

tools = Tools()

# Import points.geojson into a new vector map (overwrite any existing map)
tools.v_import(
    input="points.geojson",
    output="bench_point_import",
    overwrite=True,
)

# Extract only the point with category 1
tools.v_extract(
    input="bench_point_import",
    output="bench_point_cat1",
    cats="1",
)

# Create concentric buffer rings from 250 to 2000 meters in 250-meter steps
for distance in range(250, 2001, 250):
    tools.v_buffer(
        input="bench_point_cat1",
        output=f"bench_point_buffers_{distance}",
        type="point",
        distance=distance,
    )
