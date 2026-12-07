from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(
    expression=(
        "distill_elev_shade_norm_index_float = "
        "(double(elevation) - double(elevation_shade)) / "
        "(double(elevation) + double(elevation_shade) + 1.0)"
    )
)
