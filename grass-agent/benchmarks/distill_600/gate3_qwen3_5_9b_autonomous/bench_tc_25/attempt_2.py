from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.v_select(ainput="geology", binput=None, output="bench_geology_copy", operator="overlap", overwrite=True)
