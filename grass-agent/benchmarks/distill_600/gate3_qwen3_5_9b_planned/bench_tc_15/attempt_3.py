from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    # Step 1: Add area_sqm column to geology vector map
    tools.v_db_addcolumn(map="geology", columns="area_sqm double precision")

    # Step 2: Populate the new column with area values in meters squared using v.to.db
    # Using option='area' which calculates polygon areas.
    # unit=None keeps the result in square meters (default behavior for area option).
    # type='centroid' ensures we are working with polygon features.
    # columns specifies the name of the column to populate.
    tools.v_to_db(map="geology", type="centroid", option="area", columns="area_sqm")

    # Step 3: Copy the original vector map with the new attribute to bench_geology_area
    tools.v_copy(map="geology", output="bench_geology_area", overwrite=True)
