from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation
accumulation = tools.r_terraflow(elevation="elevation", accumulation="bench_accumulation")

# Calculate drainage direction
tools.r_flowdirection(elevation="elevation", direction="drainage_direction")

# Extract stream cells where accumulation exceeds 20
tools.r_mapcalc(expression="bench_streams = if(bench_accumulation > 20, 1, 0)", accumulation="bench_accumulation")
