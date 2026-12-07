from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    aspect="aspect",
    flags="n",
    overwrite=True,
)

tools.r_mapcalc(
    expression="bench_north_facing = if(isnull(aspect), 0, if(aspect >= 45 && aspect <= 135, 1, 0))",
    overwrite=True,
)
