from grass.tools import Tools

tools = Tools()

# Work on a copy of the geology map so that the original is not altered.
# v.to.db requires an existing table (no -p flag), so the copy must have
# attribute columns already created by v.in.region or some other means.
tools.g_copy(vector="geology,bench_geology_metrics")

# Set computational region to match the geology polygons (area extent).
# r.to.vect smooths corners of area features by default, which is not
# strictly necessary for this task but doesn't hurt either.
with grass.script.RegionManager():
    tools.g_region(vector="bench_geology_metrics", flags="a")
    tools.r_to_vect(input="elevation", output="bench_geology_metrics_tmp", type="area")

# Populate area_sqm and perimeter_m attributes from the temporary vector map
# with smoothed corners. v.to.db -c flag also prints totals for length/area.
tools.v_to_db(
    map="bench_geology_metrics_tmp",
    option="area",
    columns="area_sqm",
    units="meters",
    flags="c",
)
tools.v_to_db(
    map="bench_geology_metrics_tmp",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    flags="c",
)

# Clean up the temporary vector map.
tools.g_remove(vector="bench_geology_metrics_tmp", flags="f")
