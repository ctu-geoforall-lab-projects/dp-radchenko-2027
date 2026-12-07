from grass.tools import Tools
tools = Tools()
tools.v_to_db(map="geology", type="area", option="area", columns="area_sqm", units="hectares", overwrite=True)
