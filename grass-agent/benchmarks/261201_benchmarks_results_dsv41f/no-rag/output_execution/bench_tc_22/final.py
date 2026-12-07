from grass.tools import Tools

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="slope",
    aspect="aspect",
    format="degrees",
)

tools.r_mapcalc(
    expression="slope_class = if(slope < 5, 1, if(slope < 15, 2, if(slope < 30, 3, 4)))"
)

tools.r_colors(map="slope_class", color="viridis")

tools.r_report(map="slope_class")
