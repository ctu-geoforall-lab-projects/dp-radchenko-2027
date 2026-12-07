from grass.tools import Tools
tools = Tools()

# Step 1: Import the roads shapefile (inputs: roadsmajor; outputs: roadsmajor_imported)
tools.v_import(input="roadsmajor", output="roadsmajor_imported")

# Step 2: Convert imported roads to lines (inputs: roadsmajor_imported; outputs: roadsmajor_lines)
tools.v_to_lines(input="roadsmajor_imported", output="roadsmajor_lines")

# Step 3: Rename the lines map (inputs: roadsmajor_lines; outputs: bench_imported_roads)
tools.v_external(input="roadsmajor_lines", output="bench_imported_roads")
