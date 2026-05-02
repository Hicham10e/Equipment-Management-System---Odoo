# Equipment Management System (Odoo 17)

## Overview
The Equipment Management System is a comprehensive Odoo 17 module designed to replace manual spreadsheet tracking of computing devices, tools, phones, and accessories. It provides HR and IT departments with a robust interface to manage thousands of equipment records, track assignments to employees, handle maintenance statuses, and log assignment history natively within Odoo.

## Key Features
- **Centralized Equipment Registry:** Manage all company assets (Computers, Phones, Tools, Accessories) in one place.
- **Unique Serial Tracking:** Prevent duplicates by enforcing unique serial numbers.
- **Employee Profile Integration:** Directly view an employee's currently assigned equipment and their full historical assignment log straight from the standard HR Employee profile view.
- **Assignment System:** Assign and return equipment via quick popup wizards.
- **Historical Tracking:** Automatically logs check-out and return dates for complete auditability.
- **Status Workflows:** Move equipment systematically through states: `Available`, `Assigned`, `Maintenance`, `Lost`.
- **Advanced Security Roles:** Strict roles separating standard users (read-only equipment viewing with assignment rights) from Equipment Managers (full asset control).
- **Rich User Interface:** Intuitive Kanban, Tree, Form, and Search views for fast navigation, including a dedicated Kanban view for Assignment History and a manager-only "Employees with Equipment" overview.

---

## Installation

1. Copy the `equipment_management` folder into your Odoo `custom_addons` directory.
2. Restart the Odoo service securely.
3. Log in to your Odoo database as an Administrator.
4. Turn on **Developer Mode** (Settings -> Activate the developer mode).
5. Navigate to **Apps** -> **Update Apps List**, and click **Update**.
6. Search for `Equipment Management` in the Apps list.
7. Click **Activate** (or **Upgrade** if already installed).

---

## Access Rights & Security Roles

This module introduces two distinct security groups to keep your data safe. Once installed, go to **Settings > Users & Companies > Users**, select a user, and assign them one of the following under the "Equipment Management" section:

### 1. Equipment Manager
- **Access Level:** Full Control (Create, Read, Update, Delete).
- **Capabilities:** 
  - Register new equipment and delete corrupted records.
  - Access the "Employees with Equipment" and "Reporting" menus.
  - Change status to "Maintenance" or "Lost" (automatically closes any active assignments).
  - Recover equipment from "Maintenance" back to "Available".

### 2. Equipment User
- **Access Level:** Restricted UI Control with backend assignment rights.
- **Capabilities:**
  - Can view the catalog of available or assigned equipment.
  - Cannot create new equipment or modify/delete existing equipment records from the user interface.
  - Can assign `Available` equipment to employees or return `Assigned` equipment.

> **Note:** Because standard users cannot modify the Equipment record natively, the Assignment workflow seamlessly bypasses read-only restrictions in the background via secure `.sudo()` environments. This allows standard users to safely assign and return devices while strictly preventing them from maliciously editing the equipment's core details (like serial numbers or categories)!

---

## Step-by-Step Usage Guide

### 1. Creating Equipment
1. Navigate to the **Equipment Management** app.
2. Click **New**.
3. Fill in the required details: **Name** (e.g., MacBook Pro 14), **Serial Number**, and **Category**.
4. Save. The item is now listed as **Available**.

### 2. Assigning Equipment to an Employee
1. Open an `Available` equipment record.
2. Click the highlighted **Assign** button in the header.
3. A popup window will appear. Select the **Employee** to assign it to, verify the Assignment Date, and add any text notes.
4. Click **Save**.
5. The equipment status changes to **Assigned**, and the current employee is prominently displayed on the Kanban card.

### 3. Returning Equipment
1. Open an `Assigned` equipment record.
2. Click the **Return** button.
3. The active assignment in the "Assignment History" tab is automatically closed with today's date.
4. The equipment state changes back to **Available**.

### 4. Sending to Maintenance or Tagging as Lost
1. As an **Equipment Manager**, open any available or assigned equipment record.
2. Click **Send to Maintenance** if the item needs repairs (this will automatically end any active assignment).
3. If the item is permanently unrecoverable while in Maintenance, click **Mark as Lost**. *(Note: An item must be moved to 'Maintenance' first before it can be flagged as 'Lost').*
4. If an item is successfully repaired, simply click **Make Available** to recover it from Maintenance and move it back to the active pool.

---

## Detailed Documentation

### 1. Business Understanding
The company faced challenges managing equipment through spreadsheets:
* Lack of visibility on equipment ownership.
* No reliable assignment history.
* Poor scalability with growing data.

The objective was to build a scalable Odoo module that tracks equipment lifecycle, provides real-time visibility, maintains full assignment history natively on employee HR forms, and remains performant with large datasets.

### 2. Data Modeling
Two main models were designed:
* **Equipment (`equipment.management.equipment`):** Represents physical assets and stores core information (name, serial, category, state).
* **Assignment (`equipment.management.assignment`):** Tracks the relationship between equipment and employees.

This separation ensures a clean architecture, full historical traceability, and better database scalability.

### 3. Design Decisions
* **Modal Wizards:** Assign/Return actions utilize `target='new'` window popups for smoother user workflows.
* **State Field (Stored):** Avoided computed fields for equipment status to improve pure read/write performance in search filtering.
* **Workflow Constraints:** Strict Python rules prevent assigning already-assigned equipment, and mandate that equipment flow through 'Maintenance' before it can be 'Lost'.
* **Sudo Environments:** Systematically used `sudo()` to allow unprivileged users to alter equipment states implicitly without cracking wide-open permissions.

### 4. User Experience (UX)
The system was designed for both non-technical users and admins:
* Clear Kanban columns for each state to track devices physically.
* Color-coded badges for strong readability.
* Contextual buttons that hide themselves when a status forbids them (e.g., you cannot "Assign" an item already in "Maintenance").
* Fast HR profile integration preventing jumping between apps to verify staff loads.

### 5. Performance Considerations
To handle large datasets (10k+ records):
* Indexed frequently used fields (`serial_number`, `status`, foreign ID keys).
* Utilized native `store=True` computations for heavy lookups.
* Clean and optimized search views.
* Avoided relational duplication.

### 6. Reporting & Analytics (Manager Only)
A dedicated "Reporting" menu was implemented to track and analyze history efficiently:
* **Pivot View:** Allows multi-dimensional data analysis (e.g., viewing assignment volumes month-by-month grouped by employee or category).
* **Graph View:** Provides immediate visual breakdown (Bar, Line, or Pie charts).

### 7. Scalability & Maintainability
* Strict adherence to Odoo module standards (menu definitions are cleanly co-located with their respective XML views).
* Fully encapsulated CSS and View inheritances.
* Extensively detailed security CSV models and group separation.

### 8. Assumptions
* Equipment is exclusively assigned to exactly one employee at any given time.
* Lost equipment is permanently bricked out of the Available pool unless intercepted by an administrator at the database scale.
* Maintenance equipment is strictly out-of-order and fully unavailable for assignments.
* Assignment history is virtually permanent for auditing requirements.

---

### Conclusion
The solution transforms equipment tracking into a structured and highly-regulated system within Odoo. It guarantees that employees have robust hardware auditing, ensures IT accountability via manager-level controls, and creates an environment where datasets can scale seamlessly into the tens of thousands without operational friction.
