from grass.tools import Tools

tools = Tools()

# Binary raster: 1 where elevation > 150 m, NULL elsewhere.
tools.r_mapcalc(
    expression="bench_high_elevation = if(elevation > 150, 1, null())"
)
