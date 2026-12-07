from grass.tools import Tools
import grass.script
tools = Tools()

# Create copy of geology vector and populate area_sqm and perimeter_m attributes
with grass.script.RegionManager():
    tools.v_copy(map="geology", output="bench_geology_metrics")
    
    # Populate area_sqm and perimeter_m using v.to.db
    tools.v_to_db(
        map="bench_geology_metrics",
        type="centroid",
        option="area",
        columns=["area_sqm"],
        unit="meters"
    )
    
    tools.v_to_db(
        map="bench_geology_metrics",
        type="boundary",
        option="perimeter",
        columns=["perimeter_m"],
        unit="meters"
    )
