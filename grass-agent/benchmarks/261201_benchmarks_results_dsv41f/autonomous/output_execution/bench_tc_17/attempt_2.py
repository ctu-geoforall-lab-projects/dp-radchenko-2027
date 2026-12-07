from grass.tools import Tools
import tempfile
import os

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

fd, filter_path = tempfile.mkstemp(suffix=".txt", prefix="r_mfilter_")
try:
    with os.fdopen(fd, "w") as f:
        f.write(filter_content)

    tools.r_mfilter(
        input="elevation",
        output="bench_elevation_smoothed",
        filter=filter_path,
        repeat=1,
        title="Elevation smoothed with 5x5 moving average",
    )
finally:
    os.remove(filter_path)
