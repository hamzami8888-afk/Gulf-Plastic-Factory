<img width="1541" height="733" alt="image" src="https://github.com/user-attachments/assets/4f2b1e8d-a57c-4b84-a913-4eca5c3aafe8" />

# Gulf Plastic Factory - Cut Waste with Data Analysis + Lean Six Sigma

**Estimated Saving: 21,000 SAR / month if PLC-04 Reject Rate drops from 3.94% to below 2%**

## Second Project: Downtime Analysis

PLC-04 also loses 205 min per day = 410 pieces lost = 2,050 SAR lost. Evening shift is worst. See full analysis in [DOWNTIME_ANALYSIS.md](DOWNTIME_ANALYSIS.md).

## Third Project: Shift Performance Analysis

Evening shift loses most money: 2,870 SAR per day. Morning has worst quality with 446 defects. Night is best. See full analysis in [SHIFT_ANALYSIS.md](SHIFT_ANALYSIS.md).

Note: Evening (2,870 SAR) and Morning (2,835 SAR) lose almost the same amount, difference is only 35 SAR. Morning loses on quality, Evening loses on downtime. Both shifts need fixing, not just Evening.

**Role: Industrial Engineer | Lean Six Sigma Project**

*As an Industrial Engineer, I applied DMAIC to find the bottleneck, not just to make charts. I connected Lean Waste (Downtime) with Six Sigma Defects (Reject Rate) to find the root cause.*

![Average Reject Rate by Machine](Reject_Rate_by_PLC.png)
![Total Downtime by Machine](Downtime_by_PLC.png)

Your factory is working hard. But is it making all the money it should?

In most factories in the Gulf, material is bought but not used well. Machines run but stop a lot. Products are made, then thrown away because of quality.

This project uses Data Analysis + DMAIC + Six Sigma + 5S to find where the money goes.

## The Problem - Define
A Gulf plastic factory with 4 injection machines loses money every day from defects and downtime.

## The Data - Measure
File: Gulf_Plastic_Factory.csv, 4 machines: PLC-01, PLC-02, PLC-03, PLC-04
KPIs: Reject_Rate, Target_Achievement, Downtime_Hours

## The Findings - Analyze
PLC-01 Reject 1.89% Downtime 3.17 min
PLC-02 Reject 2.81% Downtime 6.42 min
PLC-03 Reject 1.27% Downtime 3.08 min
PLC-04 Reject 3.94% Downtime 8.54 min - Bottleneck, 556 defects, 1390 SAR cost in one day

## The Solution - Improve
1. 5S for Warehouse
2. Preventive Maintenance for PLC-04
3. Quality Checks for PLC-04

## Tools
Python, Pandas, VS Code, GitHub Copilot

## Control - 30 Day Plan
- Daily: Check the Reject Rate for PLC-04.
- After startup: Check the first 5 pieces.
- Weekly: Conduct a 5S audit.
- Success measure: PLC-04 Reject Rate drops below 2%.

## Detailed Preventive Maintenance Plan for PLC-04 - Industrial Engineer Plan

| Task | Frequency | Details | Who |
| :--- | :--- | :--- | :--- |
| Check first 5 pieces after startup | Every shift start | Measure dimensions, check for flash / short shot, stop if 2 pieces defective | Operator |
| Clean mold + check cooling | Daily | Clean mold surface, check cooling water flow, remove plastic residue | Operator |
| Lubrication + check screws | Every 7 days | Lubricate moving parts, check screw / barrel wear, tighten bolts | Maintenance Tech |
| Full inspection + calibration | Every 30 days | Calibrate temperature, pressure, cycle time, replace wear parts if Reject Rate > 2% | Industrial Engineer |

Success Target: Reject Rate for PLC-04 from 3.94% to below 2% in 30 days. Estimated saving: 700 SAR per day = 21,000 SAR per month.
