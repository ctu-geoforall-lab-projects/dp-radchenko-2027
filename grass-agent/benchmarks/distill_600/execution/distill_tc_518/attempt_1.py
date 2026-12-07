from grass.tools import Tools
import grass.script

tools = Tools()

copy_name = "distill_hospitals_elev_sample"

# Copy the hospitals vector points map (from may collide with keywords? no here)
tools.g_copy(vector="hospitals," + copy_name, overwrite=True)

# Add a double precision attribute column for the sampled elevation values
tools.v_db_addcolumn(map=copy_name, columns="dem_height double precision")

# Sample the elevation raster on its native grid and upload to the new column
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(map=copy_name, raster="elevation", column="dem_height")
