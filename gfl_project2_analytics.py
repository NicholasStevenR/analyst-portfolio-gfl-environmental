"""Application Support SLA Monitoring & IT Ticket Volume Analysis -- GFL Environmental | Seed 5053 | chart_p2.png"""
import numpy as np;import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt;import os
SEED=5053;OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng=np.random.default_rng(SEED);months=np.arange(1,25);labels=[f"M{m}" for m in months]
sla_p1=np.clip(91+rng.normal(0,2,24).cumsum()*0.05+rng.uniform(-3,3,24),83,99.5)
sla_p2=np.clip(88+rng.normal(0,2,24).cumsum()*0.04+rng.uniform(-4,4,24),79,99)
sla_p3=np.clip(94+rng.normal(0,1,24).cumsum()*0.03+rng.uniform(-2,2,24),86,99.9)
cats=["Fleet Mgmt System","Dispatch App","Customer Portal","Billing System","IoT Telematics"]
cat_vol=rng.integers(15,70,(5,24))
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,8),dpi=150)
fig.patch.set_facecolor(LGREY);ax1.set_facecolor(LGREY);ax2.set_facecolor(LGREY)
ax1.plot(months,sla_p1,color=NAVY,lw=1.8,label="Priority 1 (Critical)",marker="o",ms=3.5)
ax1.plot(months,sla_p2,color=AMBER,lw=1.8,label="Priority 2 (High)",marker="s",ms=3.5)
ax1.plot(months,sla_p3,color=TEAL,lw=1.8,label="Priority 3 (Medium)",marker="^",ms=3.5)
ax1.axhline(95.0,color=RED,ls="--",lw=1.3,label="SLA Target (95%)")
ax1.fill_between(months,sla_p1,95.0,where=(sla_p1<95.0),alpha=0.15,color=RED)
ax1.set_title("Application Support SLA Compliance Pct by Priority -- GFL Environmental",fontsize=11,color=NAVY,pad=8)
ax1.set_ylabel("SLA Compliance (%)",fontsize=9);ax1.set_ylim(72,103)
ax1.set_xticks(months[::2]);ax1.set_xticklabels(labels[::2],fontsize=7)
ax1.legend(fontsize=8,ncol=2,loc="lower right");ax1.grid(axis="y",alpha=0.3)
cat_colors=[NAVY,TEAL,AMBER,RED,SLATE];bottom=np.zeros(24)
for i,(cat,c) in enumerate(zip(cats,cat_colors)):
    ax2.bar(months,cat_vol[i],bottom=bottom,color=c,label=cat,alpha=0.82);bottom+=cat_vol[i]
ax2.plot(months,np.full(24,260),color=RED,ls="--",lw=1.5,label="Capacity Limit (260/mo)")
ax2.set_title("IT Support Ticket Volume by System -- 24-Month Trend",fontsize=11,color=NAVY,pad=8)
ax2.set_ylabel("Ticket Count",fontsize=9);ax2.set_xlabel("Month",fontsize=9)
ax2.set_xticks(months[::2]);ax2.set_xticklabels(labels[::2],fontsize=7)
ax2.legend(fontsize=8,ncol=3,loc="upper left");ax2.grid(axis="y",alpha=0.3)
plt.tight_layout(pad=1.5);plt.savefig(OUT,dpi=150,bbox_inches="tight");plt.close();print(f"Saved {OUT}")
