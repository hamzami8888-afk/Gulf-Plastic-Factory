# Shift Performance Analysis — DMAIC

## Define

Compare quality and downtime by shift to identify where production losses
concentrate and prioritize corrective actions.

## Measure

The figures below use the 95 valid hourly records in `Gulf_Plastic_Factory.csv`.
Reject Rate is weighted by production volume: total rejects divided by total
production for each shift.

| Shift | Production (pieces) | Defects (pieces) | Reject Rate | Downtime (min) | Defect cost (SAR) | Lost pieces | Downtime cost (SAR) | Total estimated loss (SAR) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morning | 17,058 | 446 | 2.6146% | 172 | 1,115 | 344 | 1,720 | 2,835 |
| Evening | 16,088 | 416 | 2.5858% | 183 | 1,040 | 366 | 1,830 | 2,870 |
| Night | 16,406 | 418 | 2.5478% | 151 | 1,045 | 302 | 1,510 | 2,555 |
| **Total** | **49,552** | **1,280** | **2.5831%** | **506** | **3,200** | **1,012** | **5,060** | **8,260** |

### Reject Rate by shift

Morning has the highest defect count (**446 pieces**) and highest weighted
Reject Rate (**2.6146%**). Evening is next by Reject Rate at **2.5858%**;
Night is **2.5478%**.

![Weighted Reject Rate by Shift](Reject_Rate_by_Shift.png)

### Downtime by shift

The shift totals are confirmed: **Evening 183 minutes**, **Morning 172
minutes**, and **Night 151 minutes**. Evening remains highest per recorded
hourly row (183 minutes across 32 rows, or 5.72 minutes per row; Morning is
5.38 across 32 rows and Night is 4.87 across 31 rows).

The combined CSV does not include `Shift`. Labels were mapped by hour from the
consistent shift labels in the PLC-02, PLC-03, and PLC-04 source files, then
applied to PLC-01. The dataset records downtime minutes, not individual stop
event counts.

### Estimated loss by shift

Defect cost uses **2.5 SAR per defective piece**. Downtime cost estimates lost
production at **one piece per 30 seconds** and **5 SAR per lost piece** (the
rate implied by the previously used estimate of 410 lost pieces costing
2,050 SAR). Therefore, each downtime minute is estimated at 10 SAR.

**Evening has the highest combined estimated loss: 2,870 SAR**, 35 SAR more
than Morning. Although Morning has the most defects, Evening's additional
downtime cost makes its combined estimated loss highest.

![Estimated Total Loss by Shift](Total_Loss_by_Shift.png)

## Analyze

Quality and downtime peak on different shifts: Morning leads in defects and
weighted Reject Rate, while Evening leads in downtime and combined estimated
loss. Evening's loss is only slightly higher than Morning's, so the cost
ranking is sensitive to the assumed downtime cost per lost piece. The data
does not identify stop causes; log stop reasons and quality defect types by
shift before claiming a root cause.

## Improve — Actions for Evening shift

1. **Training:** Give Evening-shift operators a hands-on refresher on startup
   settings, defect recognition (including flash and short shots), and the
   stop-and-escalate procedure. Record completion and verify using a short
   practical check.
2. **Maintenance check at shift start:** Have the operator and maintenance
   technician check PLC-04 mold cleanliness, cooling-water flow, alarms,
   lubrication, and visible leaks before production. Log readings and resolve
   abnormalities before startup.
3. **Supervisor check:** Approve the first five pieces after startup and review
   hourly Reject Rate and downtime records during the shift. Contain output
   and escalate when two pieces are defective or downtime exceeds the agreed
   limit.

## Control

Review Reject Rate, downtime minutes, and estimated loss by shift each week.
Keep the same cost assumptions for comparisons and update them when actual
lost-piece value and stop-cause data are available.
