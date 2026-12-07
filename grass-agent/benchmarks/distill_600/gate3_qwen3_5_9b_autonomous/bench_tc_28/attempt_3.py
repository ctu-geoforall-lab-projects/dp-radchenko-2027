from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.g_copy(
        vector="geology",
        output="bench_geology_metrics"
    )

    tools.v_to_db(
        map="bench_geology_metrics",
        type="centroid",
        option="area",
        columns=["area_sqm"],
        unit="meters",
        overwrite=True
    )

    tools.v_to_db(
        map="bench_geology_metrics",
        type="boundary",
        option="perimeter",
        columns=["perimeter_m"],
        unit="meters",
        overwrite=True
    )
