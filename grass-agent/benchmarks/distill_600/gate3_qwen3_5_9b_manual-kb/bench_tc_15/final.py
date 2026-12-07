from grass.tools import Tools
tools = Tools()

# Set region to vector map for proper extent handling
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="geology")

# Create copy of geology polygon map
tools.v_copy(map="geology", output="bench_geology_area", overwrite=True)

# Calculate area in square meters and upload to column 'area_sqm'
tools.v_to_db(map="bench_geology_area", type="area", option="area", columns="area_sqm", units="square_meters", flags={"verbose": None}, quiet=False, superquiet=None, overwrite=False, verbose=None)
