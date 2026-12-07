from grass.tools import Tools

tools = Tools()

# The task asks for a "roads" shapefile, but no such file exists in the dataset.
# The closest available vector map is 'streets'.
tools.v_import(input="streets", output="bench_imported_roads")
