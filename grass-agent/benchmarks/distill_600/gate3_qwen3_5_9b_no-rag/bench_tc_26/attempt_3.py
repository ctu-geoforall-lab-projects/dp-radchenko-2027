from grass.tools import Tools
import grass.script
tools = Tools()

accumulation = tools.d_water_flow(
    input="elevation",
    output="bench_accumulation",
    overwrite=True
)

direction = tools.d_flow_direction(
    input=accumulation,
    output="bench_direction"
)

streams = tools.r_calculator(
    map="bench_streams_raster",
    expression=f"bench_streams_raster = (bench_direction > 20) ? bench_direction : 0",
    input_a="bench_direction",
    overwrite=True
)
