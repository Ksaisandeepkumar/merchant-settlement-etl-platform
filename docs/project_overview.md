# Merchant Settlement ETL Platform

## Business Problem
Payment platforms need accurate merchant settlement pipelines to reconcile gross transaction amounts, processing fees, net settlement amounts, and settlement exceptions.

## Objective
Build a merchant settlement ETL platform that calculates fees, derives net settlement amounts, identifies exceptions, and produces merchant-level settlement reporting.

## Architecture
```text
Raw Merchant Transactions
  -> Fee Calculation
  -> Settlement Exception Detection
  -> Gold Merchant Settlement Report
```

## Key Data Engineering Concepts
- Payment reconciliation
- Settlement fee calculation
- Exception reporting
- Merchant-level aggregation

## How to Run
```bash
python src/run_pipeline.py
```

## Resume Bullet
Built a merchant settlement ETL platform that calculates processing fees and net settlement amounts, identifies pending and failed settlement exceptions, and produces Gold-level merchant settlement reports.
