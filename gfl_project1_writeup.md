# Fleet Operations Analytics & Route Completion KPI Dashboard -- GFL Environmental

## Overview
24-month fleet operations analytics for GFL Environmental's GTA operations tracking route completion rates across 4 regions (GTA North, GTA East, GTA West, Durham) and vehicle utilization rates across 4 fleet types (Heavy Trucks, Side Loaders, Roll-offs, Recycling). Base route completion target: 95%. Base utilization target: 88%. Designed for the Application Support Analyst role at GFL Environmental, Vaughan ON, simulating the operational data translation and workflow analytics responsibilities described in the posting.

## Key Findings
- GTA East route completion fell below 95% target in months 6-9 (lowest: 84.7% in M7), driven by a combination of road construction diversions and driver shortage during summer peak season -- the type of operational insight that requires translating system dispatch data into actionable crew deployment recommendations for garage supervisors.
- Heavy Truck utilization averaged 88.9% over 24 months, just above the 88% target, but showed concerning underutilization (73-78%) in months 3-4 during winter equipment maintenance cycles -- highlighting the value of predictive maintenance scheduling integrated with the Fleet Management System data.
- Recycling vehicle utilization showed the highest variability (72-96%), reflecting demand fluctuations tied to blue-box collection calendar cycles across GTA municipalities.
- GTA North consistently outperformed the 95% route completion target (avg 94.3%), providing a best-practice regional model for dispatching and routing efficiency to share across the GTA East and GTA West districts.

## Methodology
- Route completion modelled as region-specific cumulative drift time series with realistic seasonal operational patterns.
- Fleet utilization uses independent uniform distributions per vehicle type to reflect real-world mixed-fleet variability.

## Tools
Python, NumPy (seed 5052), Matplotlib, Excel (operational KPI template), Git
