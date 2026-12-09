# Jyotirva Astro — Digital service platform portfolio

[![Reference tests](https://github.com/NIKVIBEDEV/jyotirva-astro/actions/workflows/tests.yml/badge.svg)](https://github.com/NIKVIBEDEV/jyotirva-astro/actions/workflows/tests.yml)


**Status:** Product initiative. Payment and email delivery integrations require configuration and validation.

## Product goal

A branded service catalog with customer intake, online service requests, and report delivery workflows.

## Engineering design

- Separate public service information from private order records.
- Validate customer input on both the client and server.
- Keep payment confirmation server-authoritative.
- Track order and delivery states independently.
- Minimize collection and retention of customer information.

```mermaid
flowchart LR
  A[Service catalog] --> B[Order intake]
  B --> C[Order record]
  C --> D[Payment verification]
  D --> E[Report preparation]
  E --> F[Delivery workflow]
```

## QA priorities

Form validation, duplicate requests, payment callback verification, privacy protections, and delivery failure handling.

[Product website](https://jyotirvaastro.in) · [Back to portfolio](https://github.com/NIKVIBEDEV)


## Repository scope

Public design documentation and a standalone example of order-state validation. No customer records, provider keys or production code. Run: `python -m unittest -v`.
