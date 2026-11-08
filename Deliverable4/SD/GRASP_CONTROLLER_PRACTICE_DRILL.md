# GRASP & Controller Mastery Drill: From Problem Statement to Solution

This document contains two exam-grade practice problems designed according to the **FAST-NUCES CS-3004 SDA standard**:
1. **Problem 1 (Model Solution)**: Fully solved step-by-step with complete architectural reasoning, GRASP justifications, Sequence Diagram trace, and Design Class Diagram mapping.
2. **Problem 2 (Your Challenge)**: A targeted drill for you to solve using the exact framework demonstrated in Problem 1.

---

# 🏆 Problem 1 (Model Solution): FastBus Campus Shuttle Reservation

### The Problem Statement:
> A university operates an inter-campus shuttle bus service. A student logs into the portal, selects an upcoming shuttle trip (`tripId: "TRIP-402"`), selects a seat number (`seatNumber: 14`), and clicks **"Confirm Reservation"**. 
> The system must:
> 1. Check if the selected seat is still available on that trip.
> 2. Calculate the trip fare based on the student's distance and student discount status.
> 3. Generate a confirmed `ReservationTicket` containing a unique `ticketId`, `reservationTimestamp`, and `seatNumber`.
> 4. Save the reservation permanently into the database ledger.
> 
> *Classes identified in Domain Model*: `Student`, `ShuttleTrip`, `Seat`, `FarePolicy`, `ReservationTicket`, `TicketRepository`, `StudentPortalWindow`.

---

## Step 1: Find the Controller
* **Bad Candidates Eliminated**:
  * ❌ `Student`: Human actor outside the software boundary.
  * ❌ `StudentPortalWindow`: UI layer class (GUI JFrame/HTML). The Controller must be in the domain layer.
  * ❌ `Seat` / `ReservationTicket`: Passive domain data holders.
  * ❌ `TicketRepository`: Low-level database utility (knows SQL, not the business workflow).
* **Selection (Façade vs. Use-Case)**:
  * A generic Façade like `ShuttleSystem` would quickly become bloated as we add Scheduling, Driver Assignment, and Vehicle Maintenance.
  * **Selected Controller**: **`ShuttleReservationController`** (Use-Case Controller).
* **Exam Justification**:
  > *"I selected `ShuttleReservationController` as a Use-Case Controller based on the GRASP Controller pattern. It is the first domain object behind the UI layer that receives the system operation `makeReservation(...)`. It coordinates the multi-step reservation session without accumulating unrelated business logic."*

---

## Step 2: Apply Information Expert & Creator
1. **Who checks seat availability?**
   * Class: **`ShuttleTrip`**.
   * *Justification*: `ShuttleTrip` aggregates the list of all `Seat` objects for that trip. Therefore, it is the Information Expert holding the seat status data.
2. **Who calculates the final discounted fare?**
   * Class: **`FarePolicy`**.
   * *Justification*: `FarePolicy` holds base rate per kilometer and student discount percentages. It receives distance from the trip and student tier, computing the final fare.
3. **Who creates the `ReservationTicket`?**
   * Class: **`ShuttleTrip`** creates `ReservationTicket`.
   * *Justification (GRASP Creator)*: `ShuttleTrip` records the reservation, aggregates the booked seats, and holds the core data needed to initialize the ticket.
4. **Who saves the ticket to the database?**
   * Class: **`TicketRepository`** (GRASP Pure Fabrication).
   * *Justification*: A ticket is a business entity; making it run SQL violates High Cohesion. `TicketRepository` is fabricated to handle persistence.

---

## Step 3: Design Sequence Diagram (SD) Message Trace

```text
Found Message from UI Layer
           │
           ▼
[ 1: makeReservation(tripId, seatNumber, studentId) ] ────▶ ShuttleReservationController
                                                                   │
    ┌──────────────────────────────────────────────────────────────┴───────────────────────────────┐
    │ 1.1: isAvailable = checkSeatAvailability(seatNumber) ────────▶ ShuttleTrip                   │
    │                                                                   │                          │
    │ 1.2: finalFare = calculateFare(distance, studentTier) ───────▶ FarePolicy                    │
    │                                                                   │                          │
    │ 1.3: ticket = create(ticketId, seatNumber, finalFare) ───────▶ ReservationTicket [CREATED!]  │
    │                                                                (at creation height)          │
    │ 1.4: addReservation(ticket) ─────────────────────────────────▶ ShuttleTrip                   │
    │                                                                   │                          │
    │ 1.5: saveTicket(ticket) ─────────────────────────────────────▶ TicketRepository (Pure Fab)   │
    └──────────────────────────────────────────────────────────────────────────────────────────────┘
           │
           ▼
Returns: reservationConfirmation(ticketId, seatNumber, finalFare) to UI
```

### Strict Syntax Rules Followed:
1. **Found message starts at $X=40$**: No `:Actor` lifeline drawn.
2. **Hierarchical Numbering**: Root is `1:`, calls are `1.1:`, `1.2:`, `1.3:`, `1.4:`, `1.5:`.
3. **Creation Height**: `ReservationTicket`'s lifeline box is placed vertically down at the height of message `1.3: create(...)`.
4. **Return Arrows**: Dashed open arrows (`- - - - >`) carry data names (`isAvailable`, `finalFare`) with **ZERO message numbers**.

---

## Step 4: Design Class Diagram (DCD) Derivation
Every incoming message arrow in the SD becomes a public method in that class:

* **`ShuttleReservationController`**:
  * `+ makeReservation(tripId: String, seatNumber: Integer, studentId: String): ReservationConfirmation`
* **`ShuttleTrip`**:
  * `+ checkSeatAvailability(seatNumber: Integer): Boolean`
  * `+ addReservation(ticket: ReservationTicket): void`
* **`FarePolicy`**:
  * `+ calculateFare(distance: Real, studentTier: String): Money`
* **`ReservationTicket`**:
  * `- ticketId: String`
  * `- seatNumber: Integer`
  * `- farePaid: Money`
  * `+ ReservationTicket(id: String, seat: Integer, fare: Money)`
* **`TicketRepository`**:
  * `+ saveTicket(ticket: ReservationTicket): Boolean`

---
---

# 🎯 Problem 2 (Your Challenge): FastPrint Campus Kiosk System

Now, apply this exact 4-step framework to solve the following scenario:

### The Problem Statement:
> FAST-NUCES installs automated self-service printing kiosks in the library. A student approaches the kiosk, taps their RFID student card (`studentCardId: "CARD-883"`), selects a document uploaded to cloud storage (`documentId: "DOC-991"`), chooses print options (`pageRange: "1-10"`, `colorMode: "BlackAndWhite"`, `isDoubleSided: true`), and taps the screen button **"Print Document"**.
>
> The system must:
> 1. Verify the student's print account balance to ensure they have enough prepaid quota.
> 2. Read the page count and calculate the total printing cost based on color mode and duplexing options.
> 3. Deduct the computed cost from the student's account balance.
> 4. Create a new `PrintJob` specifying `jobId`, `pageCount`, and `targetPrinterId`.
> 5. Send the job to the hardware `PrinterSpooler` queue.
> 6. Record the transaction in the `PrintAuditLedger` database.
>
> *Classes in Domain Model*: `Student`, `PrintAccount`, `Document`, `PrintCostPolicy`, `PrintJob`, `PrinterSpooler`, `PrintAuditLedger`, `KioskTouchScreen`.

---

### Your Tasks to Answer:
1. **Find the Controller**:
   * Name your chosen Controller class.
   * State whether it is a **Façade** or **Use-Case** Controller.
   * Eliminate at least two bad candidates and give your 2-sentence exam justification.
2. **Assign Responsibilities (Information Expert & Creator)**:
   * Which class checks the student's balance and deducts the cost? Why?
   * Which class calculates the printing cost? Why?
   * Which class creates the `PrintJob`? Why (cite Creator rule)?
   * Which class is a **Pure Fabrication**?
3. **Write the Sequence Diagram Message Trace**:
   * Write out the hierarchical message calls (`1:`, `1.1:`, `1.2:`, etc.) from the Controller down to the domain entities and repository.
