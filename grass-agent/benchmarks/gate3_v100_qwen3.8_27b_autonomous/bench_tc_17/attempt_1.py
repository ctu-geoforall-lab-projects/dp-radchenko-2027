from grass.tools import Tools
import io

tools = Tools()

filter_content = (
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
    filter=io.StringIO(filter_content),
    repeat=1,
)
