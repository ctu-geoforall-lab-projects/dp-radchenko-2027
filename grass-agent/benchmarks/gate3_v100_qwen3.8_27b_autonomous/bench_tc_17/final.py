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

with tempfile.NamedTemporaryFile(mode="w", suffix=".filter", delete=False) as f:
    f.write(filter_content)
    filter_path = f.name

try:
    tools.r_mfilter(
        input="elevation",
        output="bench_elevation_smoothed",
        filter=filter_path,
        repeat=1,
    )
finally:
    os.unlink(filter_path)
