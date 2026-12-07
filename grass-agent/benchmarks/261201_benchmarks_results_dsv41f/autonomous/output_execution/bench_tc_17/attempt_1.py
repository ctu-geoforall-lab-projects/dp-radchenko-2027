from grass.tools import Tools
import io

tools = Tools()

filter_rules = io.StringIO(
    "TITLE     5x5 moving average\n"
    "MATRIX    5\n"
    "1 1 1 1 1\n"
    "1 1 1 1 1\n"
    "1 1 1 1 1\n"
    "1 1 1 1 1\n"
    "1 1 1 1 1\n"
    "DIVISOR   25\n"
    "TYPE      P\n"
)

tools.r_mfilter(
    input="elevation",
    output="bench_elevation_smoothed",
    filter=filter_rules,
    repeat=1,
    title="Elevation smoothed with 5x5 moving average",
)
