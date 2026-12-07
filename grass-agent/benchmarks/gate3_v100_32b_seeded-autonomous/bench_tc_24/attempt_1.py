from grass.tools import Tools
tools = Tools()

# Create a lake raster at a specified water level
tools.r_lake(elevation="elevation", water_level=35000, lake="temp_lake")

# Reclassify the lake raster to binary values (1 for lake cells, 0 elsewhere)
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(temp_lake), 0, 1)")

# Remove the temporary lake raster
tools.g_remove(type="raster", name="temp_lake")
