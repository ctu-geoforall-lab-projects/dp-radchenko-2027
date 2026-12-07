from grass.tools import Tools

tools = Tools()

tools.v_import(input="points.geojson", output="points")
tools.v_extract(input="points", cats="1", output="bench_point")

distances = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]

buffers = {}
for d in distances:
    name = f"bench_buffer_{d}"
    tools.v_buffer(input="bench_point", output=name, distance=d)
    buffers[d] = name

rings = []
for i in range(1, len(distances)):
    inner = buffers[distances[i - 1]]
    outer = buffers[distances[i]]
    ring = f"bench_ring_{distances[i - 1]}_{distances[i]}"
    tools.v_overlay(
        ainput=outer,
        atype="area",
        binput=inner,
        btype="area",
        operator="not",
        output=ring,
    )
    rings.append(ring)

tools.v_patch(input=rings, output="bench_point_buffers")
