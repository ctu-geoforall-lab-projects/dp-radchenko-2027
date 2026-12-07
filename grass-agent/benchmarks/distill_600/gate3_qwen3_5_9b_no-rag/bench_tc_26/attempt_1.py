from grass.tools import Tools
import grass.script
tools = Tools()

accumulation = tools.d8_flow_accumulation(
    elevation="elevation",
    output="bench_accumulation",
    overwrite=True
)

direction = tools.d8_drainage_direction(
    elevation="elevation",
    output="bench_direction"
)

streams = tools.r_calculator(
    map="bench_streams_raster",
    expression=f"bench_streams_raster = (bench_accumulation > 20) ? bench_accumulation : 0",
    input_a="bench_accumulation",
    overwrite=True
)
