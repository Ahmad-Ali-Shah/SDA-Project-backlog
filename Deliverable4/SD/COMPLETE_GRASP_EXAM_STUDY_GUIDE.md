# Complete SDA (CS-3004) GRASP & Design Sequence Diagram Master Guide

This guide compiles the complete mental framework, Craig Larman UML standards, exam grading keys, and worked case studies covered for **Lecture 10 (Class Diagrams, GRASP and SD)**.

---

# 🧠 Part 1: The 6 Core GRASP Concepts Decoded

```
                      [ USER CLICKS BUTTON IN UI ]
                                   │
                                   ▼
                       ┌───────────────────────┐
                       │      CONTROLLER       │ ◄─── (Concept 1: Receptionist / Coordinator)
                       └───────────┬───────────┘
                                   │ delegates
         ┌─────────────────────────┼─────────────────────────┐
         ▼                         ▼                         ▼
┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│  INFO EXPERT     │      │     CREATOR      │      │ PURE FABRICATION │
│ (Concept 2: Data │      │ (Concept 3: Who  │      │ (Concept 4: Fake │
│  owns method)    │      │  creates whom?)  │      │  DB helper class)│
└──────────────────┘      └──────────────────┘      └──────────────────┘
```

---

## Concept 1: The Controller Pattern (Slides 4–10)
* **Definition**: The very first domain object behind the UI layer that intercepts system events and coordinates workflows.
* **The Iron Invariant**: **A Controller is lazy!** It does NOT perform calculations, it does NOT execute business logic, and it does NOT touch database SQL. It coordinates and delegates.
* **Two Types**:
  1. **Façade Controller**: One class represents the whole system or physical device (`Register`, `Bank`). Used only for small systems.
  2. **Use-Case / Session Controller**: A dedicated controller for one specific workflow (`ProcessSaleController`, `NetworkScanController`, `FlightBookingController`).
* **The 4 Bad Candidates (Never Pick These as Controller)**:
  1. ❌ **Human Actor** (`Customer`, `Doctor`, `Admin`): Humans are external to the software boundary.
  2. ❌ **UI Class** (`OrderScreen`, `BookingWindow`, `ScanButton`): UI layer must remain decoupled from domain logic.
  3. ❌ **Passive Data Entity** (`Money`, `Address`, `IPAddress`): Dumb data records that only hold fields.
  4. ❌ **Low-Level Utility** (`DatabaseConnection`, `SocketChannel`): Technical tools that know nothing about business rules.
* **Bloated Controller Anti-Pattern**: When a controller handles too many use cases or calculates business rules itself.
  * *Fix*: Split into specialized Use-Case Controllers and delegate math to Information Experts.

---

## Concept 2: Information Expert (Slides 14–16)
* **The Golden Rule**: **Whoever owns the private data must own the method that operates on that data.**
* **The Catalog vs. Line Item Dynamic (Crucial Distinction)**:
  * **The Catalog Class** (`ProductDescription`, `MenuItem`, `MovieDescription`, `MedicineDescription`):
    * Represents static specifications (e.g., brand name, unit price).
    * It exists *before* any sale takes place.
    * It does NOT know who is buying it or what quantity they want.
  * **The Line Item Class** (`SalesLineItem`, `OrderItem`, `BookingLineItem`, `PrescriptionItem`):
    * Represents a specific transaction line.
    * It holds the **`quantity`** and holds a direct association pointer to its Catalog item (`private ProductDescription item;`).
  * **Who calculates Subtotal?**
    * **`LineItem` calculates subtotal!**
    * Why: `LineItem` holds the quantity, queries `item.getPrice()`, and multiplies:
      $$\text{subtotal} = \text{quantity} \times \text{unitPrice}$$
    * The Catalog item stays clean, passive, and reusable.

---

## Concept 3: The Creator Pattern (Slides 17–18)
* **Who creates Class A?** Assign Class B to create Class A if:
  1. B contains or aggregates A.
  2. B records A.
  3. B closely uses A.
  4. B has the initialization data for A.
* **The Hierarchy of Creation**:
  1. **Catalog objects are NEVER created during transactions!** (They already exist in database tables).
  2. **The Controller ONLY creates the Root Transaction Entity** (e.g., `Controller` creates `Sale` or `Booking`).
  3. **The Root Transaction Container creates its own Children** (e.g., `Sale` creates `SalesLineItem`, `Booking` creates `BookingLineItem`).
* **Creation Height Rule in Sequence Diagrams (Dr. Ejaz Slide 24 / Dr. Javaria Slide 34)**:
  * Never draw the created object at the top row ($Y=80$).
  * Drop its lifeline box down vertically to the exact height where the creation message strikes it.
  * Use a dashed open arrow (`- - - - >`) labeled `create(...)`.

---

## Concept 4: Low Coupling & High Cohesion (Slides 19–30)
* **Low Coupling**: Minimizing inter-class dependencies so changes in one class don't break others.
* **High Cohesion**: Keeping a class focused on doing one single job well.

### 🚨 The Slide 26 Bank / Ledger Anti-Pattern:
* **The Defect (High Coupling / Poor Design)**:
  `Bank` calls `AccountLedger.getAccount(accNo)`, then `Bank` calls `Account.getBalance()` directly.
  * *Why penalized*: `Bank` bypasses the ledger, knowing about both `AccountLedger` and `Account`.
* **The Fix (Low Coupling / Good Design)**:
  `Bank` calls `AccountLedger.getBalance(accNo)`. `AccountLedger` does self-call `1.1.1: a = getAccount(accNo)`, then calls `1.1.2: getBalance()` on `Account`.
  * *Why rewarded*: `Bank` only knows `AccountLedger`.

### 🚨 The Slide 29 Cohesion & Pure Fabrication Rule:
* **The Defect (Low Cohesion)**:
  A business domain class (`Student` or `Order`) writes SQL queries (`accessDB()`, `insertDB()`).
* **The Fix (Pure Fabrication)**:
  Invent an artificial technical class (`StudentRepository`, `OrderRepository`, `DeviceRepository`).
  The domain class delegates `save(entity)` to the repository, which isolates all SQL.

---

# 📊 Part 2: Master Sequence Diagram Syntax Rules

1. **Found Message**: Starts at left boundary ($X=40$) directly into the Controller. **NO Actor lifeline** in Design SDs.
2. **Hierarchical Numbering**:
   * Root: `1: methodName()`
   * First child: `1.1: childMethod()`
   * Grandchild: `1.1.1: subChildMethod()`
   * Second sibling: `1.2: nextMethod()`
3. **Return Arrows**: Dashed open arrows (`- - - - >`) labeled with the return data name. **Returns NEVER get message numbers!**
4. **Self-Calls**: Drawn as loopback arrows with nested activation bars (e.g., internal lookups).

---

# 🏆 Part 3: Canonical Worked Drills

### 1. Cinema Booking Drill
* **Scenario**: Customer books 3 tickets to Inception.
* **Controller**: `TicketBookingController` (Use-Case Controller).
* **Catalog vs. Line Item**: `MovieDescription` holds unit price ($10). `BookingLineItem` holds quantity (3) and points to `MovieDescription`.
* **Subtotal**: `BookingLineItem` calls `MovieDescription.getPrice()`, calculates $3 \times 10 = \$30$.
* **Creation**: Controller creates `Booking` at creation height; `Booking` creates `BookingLineItem`.

### 2. FastBus Shuttle Reservation Drill
* **Controller**: `ShuttleReservationController`.
* **Availability**: `ShuttleTrip` checks seat availability (Information Expert).
* **Fare**: `FarePolicy` computes discounted student fare (Information Expert).
* **Creation**: `ShuttleTrip` creates `ReservationTicket` at creation height (Creator).
* **Persistence**: `TicketRepository` saves ticket to SQLite (Pure Fabrication).

### 3. PharmaCare Dispensing Drill
* **Controller**: `MedicineDispenseController`.
* **Medicine Subtotal**: `PrescriptionItem` asks `MedicineDescription` for unit price, multiplies by quantity.
* **Insurance Co-Pay**: `InsurancePolicy` calculates patient co-pay ($20\%$).
* **Invoice Creation**: Controller creates `DispenseInvoice` at creation height.
* **Inventory**: `PharmacyInventory` deducts physical stock.
* **Persistence**: `PharmacyAuditLedger` records transaction (Pure Fabrication).
