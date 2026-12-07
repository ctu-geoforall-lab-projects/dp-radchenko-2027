from grass.tools import Tools
tools = Tools()

# Import the GeoJSON file
tools.v_import(input="points.geojson", output="imported_points")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="extracted_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_list = []
for distance in range(250, 2001, 250):
    buffer_output = f"buffer_{distance}"
    tools.v_buffer(input="extracted_point", distance=distance, output=buffer_output)
    buffer_list.append(buffer_output)

# Combine all buffer rings into a single output map
tools.v_db_connect(map="extracted_point", layer="1", database="", table="extracted_point", key="cat")
tools.v_db_addtable(map="extracted_point", layer="1", columns="buffer_name VARCHAR(255)")
tools.v_to_db(map="extracted_point", layer="1", option="name", columns="buffer_name", query_column="cat", query_layer="1")
tools.v_extract(input=buffer_list, output="bench_point_buffers", where="cat = 1")
