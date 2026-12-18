# Prioritized data request / طلب البيانات — draft

Start from existing exports and reports. Request inception-to-date for a young business; otherwise latest 12 complete months plus current partial period and as-of dates. If the available period differs, record it rather than filling gaps. Provide sanitized aggregates or approved secure extracts; do not commit originals.

| ID | Priority | Dataset / البيانات المطلوبة | Minimum fields / granularity | Decision supported | Proposed owner |
|---|---|---|---|---|---|
| D-01 | P0 | Cash and commitments / السيولة والالتزامات | Opening cash as-of, expected receipts by due date, committed payments by date, 30/60/90 days, SAR, basis | immediate continuity | finance/owner |
| D-02 | P0 | Sales, receipts, active obligations / المبيعات والعقود | job/contract ID, service line, agreement/visit/invoice/payment dates, net/gross amounts, tax status if recorded, outstanding visits/balances, status | actual sales, cash, delivery liability | finance/operations |
| D-03 | P0 | People & capacity / الفريق | role/trade, headcount, availability by week, fixed/subcontract, committed workload; aggregates only | ability to fulfill | operations |
| D-04 | P1 | Expenses / المصروفات | monthly expense categories, fixed vs variable classification, due vs paid, SAR, allocation basis | burn and cost structure | finance |
| D-05 | P1 | Job records / سجل الأعمال | service code, visit duration, technician-hours, travel, parts, subcontract, rework, revenue, completion status | cost-to-serve and bottlenecks | operations |
| D-06 | P1 | Lead & quote history / العملاء المحتملون | anonymous lead ID, date, channel/campaign, city/eligibility, quote, acceptance, payment status, loss reason/source | acquisition and conversion | sales/marketing |
| D-07 | P1 | Campaign spend / الحملات | channel/campaign/date/geography, spend, impressions, conversations, qualified leads and paid outcomes if traceable | funnel economics | marketing |
| D-08 | P1 | Service/pricing/contracts / التسعير والعقود | current approved terms, prices, inclusions/exclusions, payment terms, refunds, warranty, subcontract terms | offer and contractual commitments | owner |
| D-09 | P1 | Assets & suppliers / الأصول والموردون | asset type, available quantity, condition, lease/ownership, maintenance, supplier lead times | field-service readiness | operations |
| D-10 | P1 | Legal documents / الوثائق النظامية | legal name/status and verified activity coverage, licenses, insurance, VAT registration status if applicable; redacted references | legal workstream brief | owner |
| D-11 | P1 | Organization & strategy / الإدارة | roles, responsibilities, goals, decisions, time constraints, available resources | mandate and operating model | owner |
| D-12 | P2 | Quality & feedback / الجودة | redacted complaints, callbacks, cancellations, rework, response time, reviews, verified projects | quality and retention | operations |

For each ID record request date, owner (confirmed/proposed), due date (or TBD), period, receipt status (not-requested/requested/received/partial/unavailable), source locator, usability, gap IDs and next action. Do not represent this draft as already requested.
