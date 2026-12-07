from grass.tools import Tools

tools = Tools()

# Aspect in degrees clockwise from North (0=N, 90=E, 180=S, 270=W);
# flat areas get -9999 with the -n flag.
tools.r_slope_aspect(
    elevation="elevation",
    aspect="aspect_azimuth",
    format="degrees",
    precision="FCELL",
    flags="n",
)

# North-facing = azimuth in [315, 360] or [0, 45]; everything else (incl. flat/NULL) = 0
tools.r_mapcalc(
    expression=(
        "bench_north_facing = "
        "if(isnull(aspect_azimuth), 0, "
        "if(aspect_azimuth >= 315.0 || aspect_azimuth <= 45.0, 1, 0))"
    )
)
