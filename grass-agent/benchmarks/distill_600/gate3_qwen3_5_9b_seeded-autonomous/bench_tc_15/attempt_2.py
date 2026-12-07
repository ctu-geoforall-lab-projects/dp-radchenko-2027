from grass.tools import Tools
tools = Tools()
tools.v_to_db(map="geology", layer="1", type="centroid", option="area", columns="area_sqm", units="hectares", format="json")
result_area_ha = tools.g_json("v_to.db")[0]["features"]
import json
import math
areas_m2 = [float(f["properties"]["area_sqm"]) * 10000 for f in result_area_ha]
tools.v_db_update(map="geology", layer="1", columns=math.floor, where="type('v_to.db')")
