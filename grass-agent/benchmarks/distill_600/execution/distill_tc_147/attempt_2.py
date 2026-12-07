from grass.tools import Tools
tools = Tools()

tools.r_neighbors(input="elevation", output="distill_elev_mean_9x9", size=9, method="average", nprocs=-1, memory=2000)
tools.r_neighbors(input="elevation", output="distill_elev_sd_9x9", size=9, method="stddev", nprocs=-1, memory=2000)
tools.r_mapcalc(expression="distill_elev_zscore_9x9 = (elevation - distill_elev_mean_9x9) / distill_elev_sd_9x9", nprocs=-1)
