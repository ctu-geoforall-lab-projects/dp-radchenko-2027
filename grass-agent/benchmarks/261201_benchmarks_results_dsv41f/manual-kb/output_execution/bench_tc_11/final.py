from grass.tools import Tools
tools = Tools()

tools.v_import(input="points.geojson", output="points", overwrite=True)
tools.v_extract(input="points", type="point", cats="1", output="bench_point", overwrite=True)

distances = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
ring_maps = []

for i, dist in enumerate(distances):
    outer = f"bench_point_buffer_{dist}"
    tools.v_buffer(
        input="bench_point",
        type="point",
        distance=dist,
        output=outer,
        overwrite=True,
    )

    if i == 0:
        ring = outer
    else:
        inner = f"bench_point_buffer_{distances[i - 1]}"
        ring = f"bench_point_ring_{dist}"
        tools.v_overlay(
            ainput=outer,
            atype="area",
            binput=inner,
            btype="area",
            operator="not",
            output=ring,
            overwrite=True,
        )

    ring_maps.append(ring)

tools.v_patch(input=ring_maps, output="bench_point_buffers", overwrite=True)
