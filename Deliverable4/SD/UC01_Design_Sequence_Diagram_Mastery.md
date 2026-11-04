# UC-01: Scan Network Devices — Final Approved Design Sequence Diagram (SD)

## 1. Visual & UML Standards Lock (Memory & Rule Reference)
Every Design Sequence Diagram (SD) in Deliverable 4 follows these locked standards:
1. **Pure Black & White Styling**:
   - All boxes, frames, and activation bars use `fillColor=#ffffff;strokeColor=#000000;fontColor=#000000`.
   - All message labels use `verticalAlign=bottom;labelBackgroundColor=none;` so text sits cleanly above the arrow with no dark-mode background blocks.
   - Lifeline headers use rounded rectangles (`rounded=1;arcSize=12;whiteSpace=wrap;html=1;`).
   - Combined fragments (`alt`, `loop`, `opt`) use `shape=umlFrame;width=50;height=22;` (clean UML pentagon tag, no `[-]` collapse icon).
2. **No Actor Lifeline in Design SD**:
   - Design SD starts with a **found message** (`1: startScan(addressRange, discoveryMethod)`) entering the GRASP Controller (`scanController : NetworkScanController`) from the left boundary (`X=40`).
3. **Creation Height Rule (Dr. Ejaz Slide 24)**:
   - Dynamically instantiated objects (`scan : NetworkScan` and `dev : NetworkDevice`) are placed at the vertical height of their `create(...)` message, with the dashed open-arrow striking the left edge of the object box.
4. **Zero Underscores & Exact Domain Model Names**:
   - Class, method, attribute, and constant names use pure `camelCase` / `PascalCase` with zero underscores (`"ArpProbing"`, `"PassiveSniffing"`, `"FactoryHardware"`, `"RandomizedPrivate"`, `"KnownHardware"`, `"UnverifiedPrivate"`, `"RogueSuspicious"`).
5. **Direct XML-to-SVG/PNG Rendering**:
   - Always render `.drawio.xml` via [`xml2svg.py`](file:///home/ahmad-ali/.gemini/antigravity/brain/16e80ddd-0c50-4c39-9cc3-c1549286e429/scratch/xml2svg.py) + headless Chrome and verify via `read_file`.

---

## 2. The 7 Lifelines of UC-01 (`Scan Network Devices`)

| # | Lifeline Instance : Class | GRASP Role | X Center | Y Top |
|---|---|---|---|---|
| 1 | `scanController : NetworkScanController` | **Controller** (System event coordinator) | `400` | `80` |
| 2 | `prober : ArpProber` | **Pure Fabrication** (Active L2 ARP probing) | `650` | `80` |
| 3 | `sniffer : PassiveSniffer` | **Pure Fabrication** (Passive broadcast packet capture) | `850` | `80` |
| 4 | `scan : NetworkScan` | **Creator / Information Expert** (Created at Y=450) | `1060` | `450` |
| 5 | `dev : NetworkDevice` | **Domain Entity** (Created inside loop at Y=560) | `1270` | `560` |
| 6 | `profileSpec : DeviceProfileSpecification` | **Information Expert** (OUI & IEEE Bit-1 classification) | `1520` | `80` |
| 7 | `deviceRepo : DeviceRepository` | **Pure Fabrication** (SQLite device persistence) | `1780` | `80` |

---

## 3. Approved Message Trace (`UC-01`)

1. **`1: startScan(addressRange, discoveryMethod)`** (Found message $\to$ `scanController`)
2. **`alt` Fragment — Discovery Mode**:
   - **`[discoveryMethod == "ArpProbing"]`**:
     - `1.1a: sendArpProbes(addressRange)` $\to$ `prober : ArpProber`
     - Returns `discoveredHosts`
   - **`[discoveryMethod == "PassiveSniffing"]`**:
     - `1.1b: captureBroadcastPackets(timeout)` $\to$ `sniffer : PassiveSniffer`
     - Returns `discoveredHosts`
3. **`1.2: create(scanId, startTime, discoveryMethod)`** $\to$ instantiates `scan : NetworkScan` at creation height (`Y=450`)
4. **`loop` Fragment — `[for each host in discoveredHosts]`**:
   - **`1.3: create(hardwareAddress, networkAddress)`** $\to$ instantiates `dev : NetworkDevice` at creation height (`Y=560`)
   - **`1.4: resolveDeviceType(hardwareAddress)`** $\to$ `profileSpec : DeviceProfileSpecification`
     - Returns `manufacturerName, addressType`
   - **`alt` Fragment — Device Classification**:
     - **`[addressType == "FactoryHardware"]`**:
       - `1.5a: setProfile(manufacturerName, "KnownHardware")` $\to$ `dev : NetworkDevice`
     - **`[addressType == "RandomizedPrivate"]`**:
       - `1.5b: setProfile("PrivateDevice", "UnverifiedPrivate")` $\to$ `dev : NetworkDevice`
     - **`[else]`**:
       - `1.5c: setProfile("UnrecognizedDevice", "RogueSuspicious")` $\to$ `dev : NetworkDevice`
   - **`1.6: addDiscoveredDevice(dev)`** $\to$ `scan : NetworkScan`
   - **`1.7: saveDevice(dev)`** $\to$ `deviceRepo : DeviceRepository` (returns `isPersisted`)
5. **`1.8: calculateDiscoveredCount()`** $\to$ `scan : NetworkScan` (returns `totalDiscovered`)
6. **Return**: `scanSummary(scanId, totalDiscovered, deviceList)` to caller (`X=40`).

---

## 4. Synced File Locations
- **Draw.io XML**:
  - [`/home/ahmad-ali/Downloads/UC_01_SD.drawio (1).xml`](file:///home/ahmad-ali/Downloads/UC_01_SD.drawio%20(1).xml)
  - [`/home/ahmad-ali/Downloads/sdaAll/Final_Updated_One/Deliverable4/UC_01_SD.drawio.xml`](file:///home/ahmad-ali/Downloads/sdaAll/Final_Updated_One/Deliverable4/UC_01_SD.drawio.xml)
  - [`/home/ahmad-ali/SDA-Project-backlog/Deliverable4/UC_01_SD.drawio.xml`](file:///home/ahmad-ali/SDA-Project-backlog/Deliverable4/UC_01_SD.drawio.xml)
  - [`/home/ahmad-ali/Downloads/sdaAll/phase4_design_and_code/UC01_Design_Sequence_Diagram/UC_01_SD.drawio.xml`](file:///home/ahmad-ali/Downloads/sdaAll/phase4_design_and_code/UC01_Design_Sequence_Diagram/UC_01_SD.drawio.xml)
- **Rendered PNG**:
  - [`/home/ahmad-ali/Downloads/UC_01_SD.drawio.png`](file:///home/ahmad-ali/Downloads/UC_01_SD.drawio.png)
  - [`/home/ahmad-ali/Downloads/sdaAll/Final_Updated_One/Deliverable4/UC_01_SD.png`](file:///home/ahmad-ali/Downloads/sdaAll/Final_Updated_One/Deliverable4/UC_01_SD.png)
  - [`/home/ahmad-ali/SDA-Project-backlog/Deliverable4/UC_01_SD.png`](file:///home/ahmad-ali/SDA-Project-backlog/Deliverable4/UC_01_SD.png)
