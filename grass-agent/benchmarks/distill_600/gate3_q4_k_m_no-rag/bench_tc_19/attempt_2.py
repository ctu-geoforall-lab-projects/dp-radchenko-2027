from grass.tools import Tools

tools = Tools()

# r.mapcalc with an "if" expression:
#   value = original_value if condition else NULL
tools.r_mapcalc(
    expression="bench_elevation_below_200 = elevation if elevation <= 200 else null"
)
