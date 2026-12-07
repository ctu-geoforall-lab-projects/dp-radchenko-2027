from grass.tools import Tools
tools = Tools()

# Convert polygon boundaries of the zipcodes vector layer to line features
tools.v_to_lines(input="zipcodes", output="distill_zipcodes_lines")
