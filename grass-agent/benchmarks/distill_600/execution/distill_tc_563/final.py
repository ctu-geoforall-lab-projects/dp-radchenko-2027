from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="zipcodes",
    type="area",
    where="ZIPNUM > 27610",
    output="distill_zipcodes_over_27610",
)
