from grass.tools import Tools
tools = Tools()

# Import the schools shapefile into the current mapset.
# The dataset already lists a 'schools' vector (points); we import the
# supplied schools.shp as a working copy to avoid overwriting the existing map.
tools.v_in_ogr(input="schools.shp", output="schools_imported")

# Create 500-meter buffers around the school points.
tools.v_buffer(input="schools_imported", output="bench_school_buffers", type="point", distance=500)
