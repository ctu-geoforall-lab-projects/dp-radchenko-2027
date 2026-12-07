from grass.tools import Tools

tools = Tools()

# Import the GeoJSON points
tools.v_in_ogr(input="points.geojson", output="bench_points")

# Extract the point with cat=1
tools.v_extract(
    input="bench_points",
    cats="1",
    type="point",
    output="bench_point",
)

# Build concentric 250 m buffers from 250 m up to 2000 m.
# Use -t so that categories/attributes are transferred (v.overlay and
# v.extract require a populated attribute table on the input).
distances = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
buffers = []
for d in distances:
    bname = f"bench_buf_{d}"
    tools.v_buffer(
        input="bench_point",
        type="point",
        distance=d,
        output=bname,
        flags="t",
    )
    buffers.append(bname)

# First ring is the disc at 250 m (no inner region to subtract)
rings = []
rings.append(buffers[0])

# Subsequent rings are outer buffer minus previous buffer
for i in range(1, len(buffers)):
    rname = f"bench_ring_{distances[i]}"
    tools.v_overlay(
        ainput=buffers[i],
        atype="area",
        binput=buffers[i - 1],
        btype="area",
        operator="not",
        output=rname,
    )
    rings.append(rname)

# Combine all rings into the final output map
tools.v_patch(
    input=rings,
    output="bench_point_buffers",
)
