# FAST-NUCES SDA (CS-3004) Lecture 10 & GRASP Exam Mastery Guide

## 1. Executive Grounding & Craig Larman Alignment (3rd Edition)

This guide decodes **Lecture 10 (Class Diagrams, GRASP and SD)** taught by Dr. Javaria Imtiaz, Mr. Basharat Hussain, and Mr. Majid Hussain, directly correlated with Craig Larman's *Applying UML and Patterns* (3rd Edition):
* **Chapter 14**: On to Object Design (RDD and GRASP principles).
* **Chapter 15**: Interaction Diagram Notation (Sequence & Communication Diagrams).
* **Chapter 16**: GRASP: Designing Objects with Responsibilities (Creator, Information Expert, Low Coupling, High Cohesion, Controller).
* **Chapter 17**: Determining Visibility (Attribute & method visibility).
* **Chapter 18**: Design Class Diagrams (DCD) and Java Code Mapping.
* **Chapter 22**: More GRASP Patterns (Polymorphism, Pure Fabrication, Indirection, Protected Variations).

---

## 2. The 6 GRASP Patterns — Key Points & Exam Litmus Tests

### 1. Controller (Larman Ch 16.8)
* **Problem**: What first object in the domain layer receives and coordinates a system event from the UI?
* **Solution Options**:
  1. **Façade Controller**: One class represents the overall system (`Register`, `Bank`). Used in simple/small applications.
  2. **Session / Use-Case Controller**: One class represents a single use case workflow (`ProcessSaleHandler`, `NetworkScanController`). Used when the Façade becomes bloated.
* **The Bloated Controller Anti-Pattern**: Occurs when a controller has too many responsibilities or directly performs business logic and math calculations.
* **Exam Rule**: A Controller **must only delegate and coordinate**; it never executes core business rules itself!

### 2. Information Expert (Larman Ch 16.5)
* **Problem**: What is the general principle of assigning responsibilities to objects?
* **Solution**: **Assign responsibility to the class that has the information required to fulfill it.**
* **Exam Rule**: The class holding the data gets the method. E.g., `VideoStore` holds all videos $\to$ gets `getAllVideos()`; `ProductDescription` holds unit price; `SalesLineItem` holds quantity $\to$ `SalesLineItem` gets `getSubtotal()`.

### 3. Creator (Larman Ch 16.4)
* **Problem**: Who should be responsible for creating new instances of a class?
* **Solution**: Class $B$ creates Class $A$ if one or more hold:
  1. $B$ aggregates $A$
  2. $B$ contains $A$
  3. $B$ records $A$
  4. $B$ closely uses $A$
  5. $B$ has the initializing data for $A$
* **Exam Rule**: E.g., `Register` records `Sale` $\to$ `Register` creates `Sale`. `Sale` contains `SalesLineItem` $\to$ `Sale` creates `SalesLineItem`.

### 4. Low Coupling (Larman Ch 16.6)
* **Problem**: How to support low dependency, low change impact, and high reuse?
* **Solution**: Assign responsibilities so that classes do not know too much about each other's inner workings.
* **Exam Rule (Slide 26)**: If Class $A$ needs data from Class $C$ through Class $B$, $A$ must **never** call $C$ directly. $A$ calls $B$, and $B$ calls $C$. Direct calls between $A$ and $C$ get stamped **"Poor Design"** and lose 50-70% marks.

### 5. High Cohesion (Larman Ch 16.7)
* **Problem**: How to keep complexity manageable?
* **Solution**: Assign responsibilities so that all functions of a class are closely related to a single, well-defined purpose.
* **Exam Rule**: Low cohesion and high coupling often go together. Mixing business calculations with database I/O is a severe cohesion defect.

### 6. Pure Fabrication (Larman Ch 22.2)
* **Problem**: What if assigning a responsibility to a domain class violates High Cohesion or Low Coupling?
* **Solution**: Create an **artificial convenience class** not present in the real-world domain model (e.g., `PersistentStorage`, `DeviceRepository`, `DB`) to handle cross-cutting technical concerns like database persistence.
* **Exam Rule (Slide 29)**: Having `:Student` do `accessDB()` and `insertDB()` is Low Cohesion. Fabricating a `:DB` or `Repository` class and calling `insert(student)` maintains High Cohesion.

---

## 3. Sequence Diagram (SD) Visual & Syntactic Standards

1. **No Actor Lifeline in Design SDs**:
   * SSDs contain `:Actor` and `:System`.
   * Design SDs begin with a **found message** (arrow from left margin $X=40$) entering the Controller.
2. **Creation Height Rule (Dr. Ejaz Slide 24 / Dr. Javaria Slide 34)**:
   * Dynamically created objects (`create(...)`) are drawn vertically at the Y-level of the creation message. The dashed open arrow strikes the left edge of the box.
3. **Hierarchical Decimal Numbering (Slide 26 & 37)**:
   * Root call = `1:`
   * Child call = `1.1:`
   * Sub-child call = `1.1.1:`
   * Second sibling call = `2:`, `2.1:`
4. **Return Arrows**:
   * Dashed open arrows (`- - - - >`).
   * **NEVER give return arrows a message number!** (E.g., `return price` is unlabeled or just data name, never `1.2: return price`).
5. **Self-Calls (Loopbacks)**:
   * Used when an object executes an internal lookup or helper (e.g., `1.1.1: a = getAccount(accNo)` in Slide 26 or `1.1.1: desc = get(itemID)` in Slide 36).

---

## 4. The 4 Exam Question Archetypes & Scoring Rubric

### Archetype 1: "Critique the Design & Redraw" (Slide 26)
* **Scenario**: Controller calls `Account` directly instead of through `AccountLedger`.
* **Rubric**:
  - Name **Low Coupling** and cite why (ripple effects, brittle dependencies) $\to$ **+2.0 Marks**.
  - Name **Information Expert** (Ledger holds Accounts, Ledger must query) $\to$ **+2.0 Marks**.
  - Redraw SD with hierarchical delegation (`1:`, `1.1:`, `1.1.1:`, `1.1.2:`) $\to$ **+3.0 Marks**.

### Archetype 2: "SSD to Design SD" (Slide 33 $\to$ Slides 34, 37, 43, 45)
* **Rubric**:
  - Starts at Controller via found message (no Actor) $\to$ **+1.0 Mark**.
  - Correct Creator for child objects at creation height $\to$ **+2.0 Marks**.
  - Information Expert lookup (`ProductCatalog` for specs, `LineItem` for subtotal) $\to$ **+2.0 Marks**.
  - Clean message numbering (no numbered returns) $\to$ **+1.0 Mark**.

### Archetype 3: "Design SD to Design Class Diagram (DCD)" (Slide 39 & 46)
* **Rubric**:
  - Add received messages as public methods (`+`) in the callee classes $\to$ **+2.0 Marks**.
  - Add directional navigability arrows (`──>`) matching call flow $\to$ **+2.0 Marks**.
  - Explicit attribute visibility (`-`), parameter types, and return types $\to$ **+2.0 Marks**.

### Archetype 4: "Java Code Mapping" (Slide 13 & 38)
* **Rubric**:
  - Permanent association declared as private field $\to$ **+1.5 Marks**.
  - Method signature matching SD $\to$ **+1.5 Marks**.
  - Body accurately invoking delegation $\to$ **+2.0 Marks**.
