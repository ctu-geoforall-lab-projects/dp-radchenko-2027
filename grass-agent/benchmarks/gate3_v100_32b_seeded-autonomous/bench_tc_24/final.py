from grass.tools import Tools
tools = Tools()

# Create a lake raster at a specified water level using a random seed point
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="p")
    tools.r_random(input="elevation", npoints="1", seed=42, vector="seed_point")
    tools.v_to_rast(input="seed_point", output="seed_raster", use="cat", value="1")

# Create a lake raster at a specified water level
tools.r_lake(elevation="elevation", water_level=35000, lake="temp_lake", seed="seed_raster")

# Reclassify the lake raster to binary values (1 for lake cells, 0 elsewhere)
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(temp_lake), 0, 1)")

# Remove the temporary lake raster and seed raster
tools.g_remove(type="raster", name="temp_lake")
tools.g_remove(type="raster", name="seed_raster")
tools.g_remove(type="vector", name="seed_point")
