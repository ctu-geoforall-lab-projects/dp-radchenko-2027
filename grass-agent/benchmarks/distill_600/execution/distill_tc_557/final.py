from grass.tools import Tools
tools = Tools()

# 400 m buffer around hospitals (fused/dissolved by default)
tools.v_buffer(
    input="hospitals",
    type="point",
    distance=400,
    output="distill_hospitals_zone_400m",
)

# Fire stations located inside the hospital buffer zone
tools.v_select(
    ainput="firestations",
    atype="point",
    binput="distill_hospitals_zone_400m",
    btype="area",
    operator="within",
    output="distill_firestations_near_hosp",
)

# 150 m buffer around the selected fire stations (fused/dissolved by default)
tools.v_buffer(
    input="distill_firestations_near_hosp",
    type="point",
    distance=150,
    output="distill_selected_fire_buf150m",
)
