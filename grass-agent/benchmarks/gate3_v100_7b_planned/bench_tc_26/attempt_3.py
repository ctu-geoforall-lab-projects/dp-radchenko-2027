from grass.tools import Tools
tools = Tools()

# Step 1: r.fill.dir
flow_direction = "flow_direction"
flow_accumulation = "flow_accumulation"
tools.r_fill_dir(input="elevation", output="elevation", direction=flow_direction)

# Step 2: r.flow
tools.r_flow(elevation="elevation", aspect=flow_direction, flowaccumulation=flow_accumulation)

# Step 3: r.series.accumulate
tools.r_series_accumulate(input=flow_accumulation, output="bench_accumulation", lower=20)

# Step 4: r.water.outlet
stream_cells = "stream_cells"
with grass.script.RegionManager():
    tools.g_region(elevation="elevation")
    tools.r_water_outlet(input=flow_direction, output=stream_cells, coordinates="635000,216500")

# Step 5: v.extract
bench_streams_raster = "bench_streams_raster"
tools.v_extract(input="streams", layer="1", cats=stream_cells, output=bench_streams_raster)
