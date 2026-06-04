"""Fleet Operations Analytics & Route Completion KPI Dashboard -- GFL Environmental | Seed 5052 | chart_p1.png"""
import numpy as np;import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt;import os
SEED=5052;OUT=os.path.join(os.path.dirname(__file__),"chart_p1.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng=np.random.default_rng(SEED);months=np.arange(1,25);labels=[f"M{m}" for m in months]
regions=["GTA North","GTA East","GTA West","Durham"];reg_colors=[NAVY,TEAL,AMBER,SLATE]
cr={r:np.clip(91+rng.normal(0,1.5,24).cumsum()*0.05+rng.uniform(-3,3,24),83,99) for r in regions}
vehicles=["Heavy Trucks","Side Loaders","Roll-offs","Recycling"];veh_util=rng.uniform(72,96,(4,24))
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,8),dpi=150)
fig.patch.set_facecolor(LGREY);ax1.set_facecolor(LGREY);ax2.set_facecolor(LGREY)
for r,c in zip(regions,reg_colors): ax1.plot(months,cr[r],color=c,lw=1.8,label=r,marker="o",ms=3.5)
ax1.axhline(95.0,color=RED,ls="--",lw=1.2,label="Route Completion Target (95%)")
ax1.fill_between(months,cr["GTA East"],95.0,where=(cr["GTA East"]<95.0),alpha=0.12,color=RED)
ax1.set_title("Route Completion Rate by Region -- GFL Environmental GTA Operations",fontsize=11,color=NAVY,pad=8)
ax1.set_ylabel("Completion Rate (%)",fontsize=9);ax1.set_ylim(76,102)
ax1.set_xticks(months[::2]);ax1.set_xticklabels(labels[::2],fontsize=7)
ax1.legend(fontsize=8,ncol=2,loc="lower right");ax1.grid(axis="y",alpha=0.3)
veh_colors=[NAVY,TEAL,AMBER,SLATE]
for i,(v,c) in enumerate(zip(vehicles,veh_colors)): ax2.plot(months,veh_util[i],color=c,lw=1.8,label=v,marker="o",ms=3.5)
ax2.axhline(88.0,color=RED,ls="--",lw=1.2,label="Utilization Target (88%)")
ax2.set_title("Fleet Vehicle Utilization Rate by Type -- 24-Month Trend (%)",fontsize=11,color=NAVY,pad=8)
ax2.set_ylabel("Utilization (%)",fontsize=9);ax2.set_xlabel("Month",fontsize=9);ax2.set_ylim(60,102)
ax2.set_xticks(months[::2]);ax2.set_xticklabels(labels[::2],fontsize=7)
ax2.legend(fontsize=8,ncol=2,loc="lower right");ax2.grid(axis="y",alpha=0.3)
plt.tight_layout(pad=1.5);plt.savefig(OUT,dpi=150,bbox_inches="tight");plt.close();print(f"Saved {OUT}")
