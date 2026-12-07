from grass.tools import Tools
tools = Tools()

# Set computational region to the extent of the geology and elevation maps
with grass.script.RegionManager():
    tools.g_region(n="318500", s="-16000", w="124000", e="963000", res="500", flags="p")

# Calculate the mean elevation for each geology polygon
tools.v_rast_stats(map="geology", type="area", raster="elevation", column_prefix="elev", method="average")
tools.v_export(input="geology", output="bench_geology_elevation")
