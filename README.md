# Phoenix Technologies – Phase 1

## 1. Business Overview

Phoenix Technologies is a smartphone assembly and retail business offering budget, mid-range and premium smartphones.
The company procures electronic components from suppliers and assembles finished devices.
Each smartphone is tracked using serial numbers, IMEI numbers and installed component details.
Quality inspections ensure that devices meet quality standards before distribution.
ERPNext manages procurement, inventory, manufacturing, quality control and sales.

## 2. Phase 1 – Customizations

**All Phase 1 customizations were developed manually without AI-assisted coding using Frappe and ERPNext v16.**

### 2.1 Smart Phone Mapping – Custom DocType

- Developed a custom DocType for device-level traceability.
- Maintained device serial numbers, dual IMEI numbers and manufacturing references.
- Implemented a child table to track installed components and their serial numbers.

### 2.2 Automated Device Mapping – Document Hooks

- Implemented an `on_submit` hook for Stock Entry.
- Automatically creates Smart Phone Mapping records upon submission of manufacturing Stock Entries.
- Fetches and maps relevant data from multiple interconnected DocTypes.
- Establishes traceability between finished devices and their installed components.

### 2.3 QR Code Scanning

- Implemented QR code scanning within Smart Phone Mapping.
- Extracts device and component information from QR code data.
- Automatically populates corresponding fields and child table records and other necessary validations.
- Reduces manual data entry during device registration.

### 2.4 Work Order – JavaScript Extension

Extended the standard Work Order functionality without modifying ERPNext core files.

- Added custom buttons and actions to the Work Order form.
- Implemented navigation to associated Smart Phone Mapping records.
- Enabled Quality Inspection creation for submitted device mapping records.
- Integrated device-level quality verification into the manufacturing workflow.

### 2.5 Quality-Based Warehouse Movement

- Implemented warehouse movement based on Quality Inspection results.
- Transfers approved devices from Awaiting QC to Finished Goods warehouse.
- Transfers rejected devices to the Rejected warehouse.
- Integrates manufacturing, quality control and inventory operations.

### 2.6 Manufacturing Yield Analysis – Script Report

Developed a custom Script Report based on Smart Phone Mapping records.

The report provides:

- Total manufactured devices.
- Total approved devices.
- Total rejected devices.
- Manufacturing yield percentage.

**Yield (%) = (Approved Devices / Manufactured Devices) × 100**

### 2.7 Quality Verification – Custom Print Format

- Developed a custom print format for device quality verification.
- Used Jinja templating and hooks to retrieve and display related data.
- Displays device identification, installed components and quality inspection details.
