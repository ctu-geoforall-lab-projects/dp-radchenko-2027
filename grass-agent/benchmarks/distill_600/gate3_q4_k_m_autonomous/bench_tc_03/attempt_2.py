from grass.tools import Tools
tools = Tools()

# The task refers to a "roads" shapefile, which is not available in this dataset.
# The closest listed vector map is 'streets', so we use that instead.
tools.v_import(input="streets", output="bench_imported_roads")
