from grass.tools import Tools
tools = Tools()

# Describe the boundary_region vector map to ensure it's a polygon layer
boundary_region_desc = tools.v_info(map="boundary_region")
print(boundary_region_desc)

# If boundary_region is not a polygon layer, inspect and choose the closest available vector map
if boundary_region_desc["geometry_type"] != "boundary":
    print("boundary_region is not a polygon layer. Please inspect the available vector maps and choose the closest one.")
else:
    tools.v_to_rast(input="boundary_region", output="bench_region_raster", use="attr", attribute_column="cat", type="auto", overwrite=True)
