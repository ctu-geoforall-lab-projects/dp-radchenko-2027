from grass.tools import Tools
tools = Tools()

# Use r.null to set null values for elevation values below or equal to 200 meters
tools.r_null(map="elevation", setnull="0-200")
