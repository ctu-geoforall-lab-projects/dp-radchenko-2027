from grass.tools import Tools
tools = Tools()

import io

rules = io.StringIO(
    "1 2 3   = 1    good quality\n"
    "4 5     = 2    poor quality\n"
    "*       = NULL\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
)
