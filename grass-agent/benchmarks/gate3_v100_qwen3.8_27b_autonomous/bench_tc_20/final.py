from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO(
    "1 2 = 1 residential\n"
    "3 4 = 2 commercial_industrial\n"
    "5 6 = 3 open_space\n"
    "7   = 4 water\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Broad landuse reclassification",
    overwrite=True,
)
