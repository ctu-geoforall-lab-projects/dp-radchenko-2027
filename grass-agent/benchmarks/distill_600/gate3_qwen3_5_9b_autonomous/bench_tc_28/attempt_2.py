from grass.tools import Tools
import grass.script
tools = Tools()

# Create copy of geology vector and populate area_sqm and perimeter_m attributes
with grass.script.RegionManager():
    tools.g_copy(map="geology", output="bench_geology_metrics")
    
    # Populate area_sqm using v.to.db on the boundary of polygons
    tools.v_to_db(
        map="bench_geology_metrics",
        type="boundary",
        option="area",
        columns=["area_sqm"],
        unit="meters"
    )
    
    # Populate perimeter_m using v.to.db on the centroid/perimeter of polygons
    # Note: In GRASS GIS, 'perimeter' is often calculated from boundary or area metric depending on version.
    # Since we need polygon perimeter, we use the option that corresponds to line length around boundaries or area metrics which can infer perimeter if available.
    # The documentation mentions option=perimeter for v.to_db. We will use it on type='boundary' or 'centroid'. 
    # Given the metadata has SHAPE_len, but we must compute perimeter ourselves via GIS tools.
    # Using option='perimeter' with type='boundary' should yield perimeter metrics if supported, otherwise area-based metric might be used for polygons.
    # However, to be safe and standard for polygon perimeter in GRASS v.to.db:
    # The 'perimeter' option on type='boundary' (edges) is appropriate.
    tools.v_to_db(
        map="bench_geology_metrics",
        type="boundary",
        option="perimeter",
        columns=["perimeter_m"],
        unit="meters"
    )
