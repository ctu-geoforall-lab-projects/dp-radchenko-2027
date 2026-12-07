from grass.tools import Tools
tools = Tools()
import tempfile
with tempfile.TemporaryDirectory() as tmpdir:
    rules_file = f"{tmpdir}/reclass_rules.txt"
    with open(rules_file, "w") as f:
        f.write("1 thru 8 = NULL\n9 thru 15 = 1\n16 thru 30 = 2\n*\nend\n")
    with tools.g_region(raster="elevation"):
        tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees", overwrite=True)
        tools.r_reclass(input="bench_steep_slope", output="bench_steep_reclassified", rules=rules_file, overwrite=True)
        tools.r_to_vect(input="bench_steep_reclassified", output="bench_steep", type="area", overwrite=True)
