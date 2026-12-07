from grass.tools import Tools

tools = Tools()

# Compute drainage direction from the elevation surface.
# r.drain without a direction input map finds only the lowest point that can be
# reached through directly adjacent cells <= the prior cell value; it does not
# necessarily reach the absolute lowest point in the entire elevation surface.
# The -d flag is NOT used here so that r.drain follows the steepest slope path
# between adjacent cells (default behavior).
tools.r_drain(
    input="elevation",
    output="bench_drain_dir",
    drain="bench_basin",
    start_coordinates="640000,220000",
    overwrite=True,
)
