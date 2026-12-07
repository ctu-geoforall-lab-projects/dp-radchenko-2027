from grass.tools import Tools
import grass.script
tools = Tools()

accumulation = tools.drainage_direction(
    elevation="elevation",
    output="bench_accumulation",
    overwrite=True
)

direction = tools.flow_accumulation(
    input=accumulation,
    output="bench_direction"
)

streams = tools.r_calculator(
    map="bench_streams_raster",
    expression=f"bench_streams_raster = (bench_direction > 20) ? bench_direction : 0",
    input_a="bench_direction",
    overwrite=True
)
