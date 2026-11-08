# GRASP Case Study 2: PharmaCare Medicine Dispensing & Invoicing

This case study is designed to reinforce the **Catalog vs. Line Item** dynamic, **Controller selection**, **Information Expert delegation**, **Creator**, and **Pure Fabrication**.

---

## 📋 The Problem Statement

> A customer approaches the pharmacy counter with a prescription. The pharmacist scans the customer's healthcare ID (`patientId: "PAT-772"`), enters the medicine catalog code (`medicineCode: "MED-901"`), types the quantity prescribed (`quantity: 30` tablets), and clicks the screen button **"Dispense & Bill"**.
> 
> The system must:
> 1. Look up the medicine catalog specifications (brand name and unit price per tablet).
> 2. Calculate the medicine subtotal ($quantity \times unitPrice$).
> 3. Check the patient's insurance policy to compute the patient co-pay ($20\%$ of subtotal) and the insurance-covered portion ($80\%$).
> 4. Create an official `DispenseInvoice` containing `invoiceId`, `patientCoPay`, `insuranceCoverage`, and `dispenseDate`.
> 5. Deduct the dispensed quantity from the physical stock in `PharmacyInventory`.
> 6. Record the transaction permanently in the `PharmacyAuditLedger` database.
>
> **Classes available in Domain Model**:
> `Pharmacist`, `DispenseScreen`, `MedicineDispenseController`, `MedicineDescription`, `PrescriptionItem`, `InsurancePolicy`, `PharmacyInventory`, `DispenseInvoice`, `PharmacyAuditLedger`.

---

## 🔍 Step-by-Step Solution Breakdown

### STEP 1: Identify the Controller
* **Action in Story**: The pharmacist clicks **"Dispense & Bill"**.
* **Formula**: Action + `Controller` $\longrightarrow$ **`MedicineDispenseController`**.
* **Type**: **Use-Case Controller** (it coordinates one specific use case: dispensing medication).
* **Eliminations**:
  * ❌ `Pharmacist`: External human actor.
  * ❌ `DispenseScreen`: UI layer window.
  * ❌ `MedicineDescription` / `DispenseInvoice`: Passive domain data holders.
  * ❌ `PharmacyAuditLedger`: Low-level database utility.

---

### STEP 2: The Core Dilemma — Who calculates the Medicine Subtotal?
Look at the two classes involved in pricing:

1. **`MedicineDescription` (The Catalog / Shelf Box)**:
   * Attributes: `medicineCode: "MED-901"`, `brandName: "Amoxicillin"`, `unitPrice: $0.50`.
   * *Does it know how many tablets this specific patient is buying?* **No!**
2. **`PrescriptionItem` (The Specific Patient's Line Item)**:
   * Attributes: `quantity: 30`.
   * Association: Holds a direct pointer to its `MedicineDescription` (`private MedicineDescription medicine;`).

**Who gets the method `getSubtotal()`?**
* **Winner**: **`PrescriptionItem`** is the Information Expert!
* **Why**:
  * `PrescriptionItem` owns `quantity` ($30$).
  * `PrescriptionItem` points to `MedicineDescription`.
  * `PrescriptionItem` calls `medicine.getUnitPrice()` (gets $\$0.50$).
  * `PrescriptionItem` computes: $30 \times \$0.50 = \mathbf{\$15.00}$!

---

### STEP 3: Who calculates the Insurance Co-Pay? (Information Expert)
* **What data is needed**: Subtotal ($\$15.00$) and patient co-pay percentage ($20\%$).
* **Who holds that data**: **`InsurancePolicy`** owns the coverage rules and patient discount tiers.
* **Winner**: **`InsurancePolicy`** is the Information Expert.
  * Controller calls: `coPay = calculateCoPay(subtotal: $15.00)`.
  * `InsurancePolicy` returns: `patientCoPay = $3.00` and `insuranceCovered = $12.00`.

---

### STEP 4: Who creates the `DispenseInvoice`? (Creator Pattern)
* **What is being created**: A new `DispenseInvoice` object in memory.
* **Who has all the initialization data**: The Controller (`MedicineDispenseController`) now holds the `patientId`, `patientCoPay` ($\$3.00$), and `insuranceCoverage` ($\$12.00$).
* **Winner**: **`MedicineDispenseController`** creates the `DispenseInvoice`!
* **Visual Rule**: Draw the `DispenseInvoice` box down at **creation height**, with a dashed open arrow:
  `create(invoiceId, patientCoPay, insuranceCoverage) - - - - > DispenseInvoice`.

---

### STEP 5: Who updates inventory? (Information Expert)
* **Who holds the stock counts**: **`PharmacyInventory`** holds the current warehouse counts (`stockQuantity`).
* **Winner**: **`PharmacyInventory`**.
  * Controller calls: `deductStock(medicineCode, quantity: 30)` on `PharmacyInventory`.

---

### STEP 6: Who saves to the database? (Pure Fabrication)
* Does `DispenseInvoice` write SQL queries? **NO!** (That would ruin High Cohesion).
* **Winner**: **`PharmacyAuditLedger`** (Pure Fabrication).
  * Controller calls: `recordTransaction(invoice)` on `PharmacyAuditLedger`.

---

## 📊 Complete Sequence Diagram (The Solution)

```text
Found Message from UI Screen
           │
           ▼
1: dispenseAndBill(patientId, medicineCode, qty) ──▶ MedicineDispenseController
                                                             │
  ┌──────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────┐
  │ 1.1: subtotal = getSubtotal() ───────────────────────────▶ PrescriptionItem (Info Expert)                        │
  │                                                                 │                                                │
  │                                                                 │ 1.1.1: unitPrice = getUnitPrice()              │
  │                                                                 │──────────────────────────────▶ MedicineDescription
  │                                                                 │                                                │
  │ 1.2: coPay = calculateCoPay(subtotal) ───────────────────▶ InsurancePolicy (Info Expert)                        │
  │                                                                 │                                                │
  │ 1.3: invoice = create(invoiceId, coPay, coverage) ───────▶ DispenseInvoice [CREATED AT CREATION HEIGHT!]        │
  │                                                                 │                                                │
  │ 1.4: deductStock(medicineCode, qty) ─────────────────────▶ PharmacyInventory (Info Expert)                      │
  │                                                                 │                                                │
  │ 1.5: recordTransaction(invoice) ─────────────────────────▶ PharmacyAuditLedger (Pure Fabrication DB)            │
  └──────────────────────────────────────────────────────────┬───────────────────────────────────────────────────────┘
                                                             │
                                                             ▼
                                             Returns: invoiceReceipt(invoiceId, coPay)
```

---

## 📝 The Golden Takeaways:
1. **`MedicineDescription`** is the **Catalog** (holds unit price).
2. **`PrescriptionItem`** is the **Line Item** (holds quantity and points to the catalog item).
3. **`PrescriptionItem`** calculates the subtotal because it holds quantity and has access to price.
4. **`MedicineDispenseController`** coordinates the entire sequence without doing math itself.
5. **`PharmacyAuditLedger`** is a **Pure Fabrication** that isolates SQL/database work.
