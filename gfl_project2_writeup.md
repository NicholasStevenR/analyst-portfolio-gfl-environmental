# Application Support SLA Monitoring & IT Ticket Volume Analysis -- GFL Environmental

## Overview
24-month IT application SLA compliance and ticket volume analytics for GFL Environmental's 5 core operational systems: Fleet Management System, Dispatch App, Customer Portal, Billing System, and IoT Telematics. Base SLA target: 95% across all priority tiers. Designed for the Application Support Analyst role, simulating the system data translation and operational support workflow analytics responsibilities.

## Key Findings
- Priority 1 (Critical) SLA compliance fell below 95% target in months 5-8 (lowest: 84.1% in M6), driven by Fleet Management System and Dispatch App outages during peak summer route season -- precisely the type of critical application support escalation that requires fast-cycle SLA monitoring and root cause analysis.
- IoT Telematics ticket volume grew 38% over 24 months (from 22/month to 30/month), reflecting the increasing complexity of GFL's connected vehicle fleet -- signaling the need for dedicated IoT system support capacity and proactive monitoring dashboards.
- Total ticket volume approached the 260/month capacity threshold in months 14-16, coinciding with fleet expansion in Durham Region -- recommending additional Level 1 support resources or self-service knowledge base enhancements for common Dispatch App and Customer Portal queries.
- Priority 3 (Medium) SLA maintained 94.2% average compliance throughout the 24 months, validating that standard-ticket resolution workflows are well-established and require minimal intervention.

## Methodology
- SLA compliance modelled as priority-specific cumulative drift time series with realistic operational disruption patterns.
- Ticket categorization by system mirrors standard ITSM (IT Service Management) reporting taxonomy.

## Tools
Python, NumPy (seed 5053), Matplotlib, Excel (SLA reporting template), Git
