from grass.tools import Tools
tools = Tools()

# Step 1: v.import - Import the roads shapefile
tools.v_import(input="roadsmajor", output="roadsmajor_imported")

# Step 2: v.external - Rename the imported roads map
tools.v_external(input="roadsmajor_imported", output="bench_imported_roads")
