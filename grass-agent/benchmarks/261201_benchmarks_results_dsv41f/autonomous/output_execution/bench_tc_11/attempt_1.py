from grass.tools import Tools

tools = Tools()

# Import the GeoJSON points (only listed maps exist; points.geojson is the input file)
tools.v_in_ogr(input="points.geojson", output="bench_points")

# Extract the point with cat=1
tools.v_extract(
    input="bench_points",
    type="point",
    cats="1",
    output="bench_point",
)

# Create concentric 250 m buffer rings from 250 m to 2000 m.
# Ring i is the 250*i buffer minus the previous (inner) buffer.
ring_maps = []
prev_buffer = None
distance = 250
while distance <= 2000:
    buffer_name = f"bench_buf_{distance}"
    tools.v_buffer(
        input="bench_point",
        type="point",
        distance=distance,
        output=buffer_name,
    )
    if prev_buffer is None:
        ring_name = f"bench_ring_{distance}"
        tools.v_extract(
            input=buffer_name,
            type="area",
            output=ring_name,
        )
        ring_maps.append(ring_name)
    else:
        ring_name = f"bench_ring_{distance}"
        tools.v_overlay(
            ainput=buffer_name,
            atype="area",
            binput=prev_buffer,
            btype="area",
            operator="not",
            output=ring_name,
        )
        ring_maps.append(ring_name)
    prev_buffer = buffer_name
    distance += 250

# Combine all rings into the final output map
tools.v_patch(
    input=ring_maps,
    output="bench_point_buffers",
    flags="e",
)
