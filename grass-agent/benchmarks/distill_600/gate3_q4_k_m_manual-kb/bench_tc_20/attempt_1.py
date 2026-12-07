from grass.tools import Tools

tools = Tools()

rules_file = "bench_landuse_rules.txt"

with open(rules_file, "w") as f:
    f.write("1 2 3 = 1\n")
    f.write("4 5     = 2\n")
    f.write("*       = NULL\n")

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules_file,
    title="Landuse reclassified into broad categories",
)
