from grass.tools import Tools
tools = Tools()

# Assuming the roads shapefile is named 'roads.shp' and is in the current working directory
tools.v_import(input="roads.shp", output="imported_roads", overwrite=True)

# Extract only the line features from the imported roads
tools.v_type(input="imported_roads", output="bench_imported_roads", from_type="line", overwrite=True)
