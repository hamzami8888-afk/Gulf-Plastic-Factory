# Downtime Analysis — DMAIC

## Define

Unplanned machine downtime reduces available production time. PLC-04 has the
highest downtime total among the four PLCs and is the primary target for
improvement.

## Measure

### Total downtime by PLC

| PLC_ID | Total downtime (min) |
| :--- | ---: |
| PLC-01 | 73 |
| PLC-02 | 154 |
| PLC-03 | 74 |
| PLC-04 | 205 |

Across the combined dataset, downtime totals **506 minutes**. PLC-04 accounts
for **205 minutes (40.5%)**; PLC-01, PLC-02, and PLC-03 together account for
**301 minutes**.

![Total Downtime by PLC](Downtime_by_PLC.png)

### Downtime by shift

| Shift | Total downtime (min) | Records with downtime | Total records |
| :--- | ---: | ---: | ---: |
| Night | 151 | 28 | 31 |
| Morning | 172 | 31 | 32 |
| Evening | 183 | 28 | 32 |

**Evening has the most total downtime (183 minutes).** Morning has the most
hourly records with any downtime (31). The dataset records downtime minutes,
not the number of individual stop events, so positive-downtime records are
used as a proxy for affected hours.

The combined CSV does not contain a `Shift` column. Shift labels were assigned
by hour using the consistent labels in the PLC-02, PLC-03, and PLC-04 source
files; the same hour-to-shift mapping was applied to PLC-01.

![Total Downtime by Shift](Downtime_by_Shift.png)

### Estimated lost production

Using the requested scenario of **8.54 minutes of PLC-04 downtime per day** and
one piece per 30 seconds:

`8.54 × 60 ÷ 30 = 17.08`, or approximately **17 pieces per day**.

**Data note:** 8.54 minutes is PLC-04's average downtime per hourly record in
the combined file, not its daily total. PLC-04's downtime sums to 205 minutes
across its 24 recorded hourly rows. At the same ideal production rate, that
dataset-day total corresponds to 410 pieces; use the 17-piece estimate only
when 8.54 minutes is the validated daily downtime basis.

## Analyze

PLC-04 contributes the most downtime of any single machine: 51 minutes more
than PLC-02, the next-highest PLC. Evening has the highest shift-level
downtime total, while Morning has the most records with downtime. The
aggregated data does not include failure causes, so it cannot establish why
these patterns occur. Record a reason for each stop and review the causes
before assigning a root cause.

## Improve — Maintenance plan

Baseline PLC-04 downtime is **205 minutes per recorded day**. The 50% reduction
goal is **102.5 minutes or less per recorded day** over a comparable
measurement period.

| Action | Frequency | Owner |
| :--- | :--- | :--- |
| Check cooling flow, leaks, alarms, mold condition, and record abnormal readings | Every shift start | Operator |
| Clean mold surfaces and cooling filters; remove plastic residue | Daily | Operator |
| Lubricate moving parts; inspect fasteners, clamps, screw/barrel wear, and cooling connections | Every 7 days | Maintenance Tech |
| Inspect and calibrate temperature, pressure, and cycle-time controls; replace worn parts based on inspection | Every 30 days | Maintenance Tech |
| Record each stop's start time, duration, and reason; review a downtime Pareto and countermeasures | Every stop; review weekly | Operator / Industrial Engineer |

## Control

Track PLC-04 downtime minutes daily using the same 24-hour measurement basis.
Review the weekly trend and stop-reason Pareto with Operations and Maintenance.
Success is a sustained reduction from 205 to **102.5 minutes or less per
recorded day** without an increase in the reject rate.
