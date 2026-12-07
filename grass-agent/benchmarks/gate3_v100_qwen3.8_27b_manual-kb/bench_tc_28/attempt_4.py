from grass.tools import Tools
import grass.script
tools = Tools()

grass.script.run_command('v.copy', input='geology', output='bench_geology_metrics', flags='c')

tools.v_to_db(
    map="bench_geology_metrics",
    option="area",
    columns="area_sqm",
    type="centroid",
    units="meters"
)

tools.v_to_db(
    map="bench_geology_metrics",
    option="perimeter",
    columns="perimeter_m",
    type="boundary",
    units="meters"
)
