from grass.tools import Tools

tools = Tools()

# Drainage direction from the given elevation surface.
# r.drain without a direction input map finds paths from each cell
# directly adjacent to it that are less than or equal in value,
# so it will not necessarily reach the lowest point in the entire
# elevation surface. The -d flag is used for cost surfaces, but
# the input here is an elevation surface (CELL), so the -d flag has no
# effect and can be omitted.
tools.r_drain(
    input="elevation",
    output="bench_drain_dir",
    start_coordinates="640000,220000",
    flags="c",
)

# Subwatershed basin delineated from the drainage direction map to the
# given outlet coordinate. The -b flag modifies flow directions in flat
# areas for prettier output.
tools.r_water_outlet(
    input="bench_drain_dir",
    coordinates="640000,220000",
    output="bench_basin",
    flags="b",
)
