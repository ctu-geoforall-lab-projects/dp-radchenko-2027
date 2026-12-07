from grass.tools import Tools
tools = Tools()

# Recode the 'lakes' raster: value 34300 (lakes) becomes 1, all other values become 0
tools.r_recode(
    input="lakes",
    output="bench_lakes_mask",
    rules="34300:34300:1:1\n*:34300:0:0",
    title="Bench lakes mask (1 for lake cells, 0 elsewhere)"
)
