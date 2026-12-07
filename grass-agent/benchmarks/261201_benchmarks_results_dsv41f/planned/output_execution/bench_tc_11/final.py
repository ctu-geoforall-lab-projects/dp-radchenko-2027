from grass.tools import Tools
tools = Tools()

tools.v_import(input="points.geojson", output="points", overwrite=True)
tools.v_extract(input="points", cats="1", type="point", output="bench_point", overwrite=True)

rings = []
previous_buffer = None

for distance in range(250, 2001, 250):
    buffer_map = f"bench_point_buffer_{distance}"
    tools.v_buffer(
        input="bench_point",
        type="point",
        distance=float(distance),
        output=buffer_map,
        overwrite=True,
    )

    if previous_buffer is None:
        rings.append(buffer_map)
    else:
        ring_map = f"bench_point_ring_{distance}"
        tools.v_overlay(
            ainput=buffer_map,
            binput=previous_buffer,
            atype="area",
            btype="area",
            operator="not",
            output=ring_map,
            overwrite=True,
        )
        rings.append(ring_map)

    previous_buffer = buffer_map

tools.v_patch(input=rings, output="bench_point_buffers", overwrite=True)
