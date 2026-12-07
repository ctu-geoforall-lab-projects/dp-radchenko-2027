from grass.tools import Tools
tools = Tools()

# Import the schools shapefile
tools.v_import(input="schools.shp", output="schools")

# Convert the vector map to a raster map
tools.v_to_rast(input="schools", output="schools_raster", use="cat")

# Create a 500-meter buffer around the schools
tools.r_buffer(input="schools_raster", output="bench_school_buffers", distances=500, units="meters")
