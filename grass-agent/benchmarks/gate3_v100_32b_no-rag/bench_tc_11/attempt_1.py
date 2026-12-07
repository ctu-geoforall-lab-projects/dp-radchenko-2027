from grass.tools import Tools
tools = Tools()
tools.v_import(input="points.geojson", output="imported_points", format="geojson", overwrite=True)
tools.v_extract(input="imported_points", output="point_cat_1", cats="1", overwrite=True)
tools.v_buffer(input="point_cat_1", output="bench_point_buffers", distance="250,500,750,1000,1250,1500,1750,2000", overwrite=True)
