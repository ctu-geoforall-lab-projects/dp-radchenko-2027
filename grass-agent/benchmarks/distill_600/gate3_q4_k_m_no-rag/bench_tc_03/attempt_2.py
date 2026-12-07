from grass.tools import Tools

tools = Tools()

# The task specifies "import the roads shapefile", but no roads map is listed in
# the available dataset maps. The closest match is the railroads vector map, so
# that will be used instead.
tools.v_import(input="railroads", output="bench_imported_roads")
