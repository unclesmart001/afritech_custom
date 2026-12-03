# Afritech Custom (`afritech_custom`)

Custom Frappe v16 / ERPNext application built for used-spares recovery, progressive assembly dismantling, and Kenyan tax-compliant wholesale/retail operations.

## Core Capabilities

- **Progressive Assembly Dismantling (`Assembly Dismantling Register`):** Tracks the partial or full teardown of imported parent assemblies (e.g., `TUBE-ASSY-001`) into recovered spare parts, mandatory-reason scrap, and residual open assemblies.
- **Automated Inventory & Valuation (`Repack` Stock Entries):** Generates ERPNext `Repack` Stock Entries on submission to preserve batch traceability and cost allocation across recovered components.
- **Flexible Customer-Specific Pricing:** Supports dynamic pricing tiers and customer-specific overrides alongside standard ERPNext Price Lists.
- **Kenyan Tax & eTIMS Alignment:** Structured to integrate cleanly with VAT, VAT withholding, withholding tax, and eTIMS compliance workflows.

## Local Development & Testing

```bash
# Run unit tests
bench --site afritech.local run-tests --app afritech_custom

