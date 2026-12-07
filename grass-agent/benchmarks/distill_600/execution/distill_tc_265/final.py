from grass.tools import Tools
tools = Tools()

# elevation_shade is DCELL (floating-point), while r.rescale / r.reclass only
# work on integer (CELL) rasters, so the linear rescaling to an integer 1..100
# scale is done with r.mapcalc using the map's value range.
shade_min = -4.36229358079244
shade_max = 86.8561512657098

tools.r_mapcalc(
    expression=(
        "distill_shade_rescaled_100 = "
        f"round((elevation_shade - ({shade_min})) / "
        f"({shade_max} - ({shade_min})) * 99 + 1)"
    )
)
