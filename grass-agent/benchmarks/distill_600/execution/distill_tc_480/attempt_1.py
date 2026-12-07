from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="firestations",
    type="point",
    where="CITY = 'Raleigh'",
    output="distill_firestations_raleigh",
)
