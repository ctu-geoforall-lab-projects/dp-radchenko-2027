from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="points_of_interest",
    type="point",
    where="cat <= 25",
    output="distill_poi_first_25",
)
