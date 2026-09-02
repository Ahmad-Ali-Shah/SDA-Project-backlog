# NetShield Diagrams

This file contains only diagrams. No extra explanation, just the visuals. GitHub renders every Mermaid block below automatically when this file is viewed in the repo.

---

## 1. Tier Architecture Diagram

```mermaid
flowchart TB
    subgraph T1[Tier 1: Presentation Layer]
        UI[JavaFX UI Client Layer]
        Login[Login Screen]
        Dash[Dashboard Screen]
        Devices[Device Table Screen]
        Alerts[Alerts Panel]
        Audit[Audit Log Screen]
        UI --> Login
        UI --> Dash
        UI --> Devices
        UI --> Alerts
        UI --> Audit
    end

    subgraph T2[Tier 2: Business Logic Layer]
        Mid[Java Service and Manager Classes]
        AuthS[AuthService]
        ScanS[DeviceScanService]
        DevM[DeviceManager]
        AlertM[AlertManager]
        AuditL[AuditLogger]
        TrafM[TrafficMonitorService]
        Mid --> AuthS
        Mid --> ScanS
        Mid --> DevM
        Mid --> AlertM
        Mid --> AuditL
        Mid --> TrafM
    end

    subgraph T3[Tier 3: Data Layer]
        DBF[DatabaseManager Facade]
        SQL[(SQLite via JDBC)]
        DBF --> SQL
    end

    UI -- Method Calls --> Mid
    Mid -- JDBC Calls --> DBF
```

---

## 2. Actor Capability Diagram

```mermaid
flowchart LR
    Admin((Admin))
    System((System))

    subgraph Cap[NetShield System Capabilities]
        C1[Log In]
        C2[View Connected Devices]
        C3[Approve Device]
        C4[Block Device]
        C5[View Device History]
        C6[Resolve Alert]
        C7[View Audit Log]
        C8[Search and Filter]
        C9[Export CSV Report]
        C10[Run Scheduled Network Scan]
        C11[Detect Rogue Device]
        C12[Raise Alert]
        C13[Log Every Action]
        C14[Monitor Traffic and Detect Spike]
    end

    Admin --> C1
    Admin --> C2
    Admin --> C3
    Admin --> C4
    Admin --> C5
    Admin --> C6
    Admin --> C7
    Admin --> C8
    Admin --> C9

    System --> C10
    System --> C11
    System --> C12
    System --> C13
    System --> C14
```

---

## 3. End to End Sequence Diagram, Admin Login

```mermaid
sequenceDiagram
    actor Admin
    participant UI as Login Screen (JavaFX)
    participant Auth as AuthService (Tier 2)
    participant DB as DatabaseManager Facade (Tier 3)
    participant Log as AuditLogger (Tier 2)

    Admin->>UI: Enter username and password
    UI->>Auth: validateLogin(username, password)
    Auth->>DB: getHashedPassword(username)
    DB-->>Auth: stored hash
    Auth->>Auth: compare hash
    Auth->>Log: recordEvent(login attempt)
    Log->>DB: insert audit_log row
    Auth-->>UI: success or failure
    UI-->>Admin: load Dashboard or show error
```

---

## 4. End to End Sequence Diagram, Scheduled Device Scan

```mermaid
sequenceDiagram
    participant Timer as ScheduledExecutorService
    participant Scan as DeviceScanService (Tier 2)
    participant DevM as DeviceManager (Tier 2)
    participant DB as DatabaseManager Facade (Tier 3)
    participant Alert as AlertManager (Tier 2)
    participant UI as Dashboard (Tier 1)

    Timer->>Scan: trigger scheduled scan
    Scan->>Scan: run arp a and parse output
    Scan->>DevM: compare parsed devices to known list
    DevM->>DB: query devices table
    DB-->>DevM: known device list
    DevM->>DB: insert new device as pending
    DevM->>Alert: notify new device found
    Alert->>DB: insert alert row
    Alert->>UI: push alert notification
    Scan->>DB: log scan event
```

---

## 5. End to End Sequence Diagram, Approve or Block Device

```mermaid
sequenceDiagram
    actor Admin
    participant UI as Device Table Screen (Tier 1)
    participant DevM as DeviceManager (Tier 2)
    participant DB as DatabaseManager Facade (Tier 3)
    participant Log as AuditLogger (Tier 2)

    Admin->>UI: select device and click Approve or Block
    UI->>DevM: updateStatus(deviceId, newStatus)
    DevM->>DB: update devices table
    DB-->>DevM: confirm write
    DevM->>Log: recordEvent(status change)
    Log->>DB: insert audit_log row
    DevM-->>UI: success
    UI-->>Admin: status badge updates
```

---

## 6. Use Case Diagram

```mermaid
flowchart LR
    Admin((Admin))
    System((System))

    UC1([Admin Login])
    UC2([View Connected Devices])
    UC3([Approve Device])
    UC4([Block Device])
    UC5([View Device History])
    UC6([System Detects Rogue Device])
    UC7([Alert Notification])
    UC8([Resolve Alert])
    UC9([View Audit Log])
    UC10([Search and Filter Devices])
    UC11([Export Logs or Report])
    UC12([Monitor Traffic per Device])
    UC13([Detect Traffic Spike])
    UC14([Auto Block on Spike])

    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Admin --> UC5
    Admin --> UC8
    Admin --> UC9
    Admin --> UC10
    Admin --> UC11

    System --> UC6
    System --> UC7
    System --> UC12
    System --> UC13
    System --> UC14
```

---

## 7. Class Diagram

```mermaid
classDiagram
    class Admin {
        +String username
        +String hashedPassword
        +login()
    }

    class AuthService {
        +validateLogin(username, password)
        +startSession()
    }

    class Device {
        +String ip
        +String mac
        +String hostname
        +String status
        +Date lastSeen
    }

    class DeviceScanService {
        +runScan()
        +parseArpOutput()
    }

    class DeviceManager {
        +updateStatus(deviceId, status)
        +getDeviceHistory(deviceId)
    }

    class Alert {
        +int id
        +int deviceId
        +String type
        +boolean resolved
    }

    class AlertManager {
        +raiseAlert(device)
        +resolveAlert(alertId, action)
    }

    class AuditLogger {
        +recordEvent(actor, action)
        +getEntries(filter)
    }

    class TrafficMonitorService {
        +trackConnection(device)
        +checkThreshold(device)
    }

    class DatabaseManagerFacade {
        +query()
        +insert()
        +update()
    }

    AuthService --> DatabaseManagerFacade
    DeviceScanService --> DeviceManager
    DeviceManager --> DatabaseManagerFacade
    DeviceManager --> Alert
    AlertManager --> DatabaseManagerFacade
    AlertManager --> Alert
    AuditLogger --> DatabaseManagerFacade
    TrafficMonitorService --> AlertManager
    Admin --> AuthService
    Device --> DeviceManager
```

---

## 8. Entity Relationship Diagram

```mermaid
erDiagram
    ADMINS {
        int id PK
        string username
        string hashed_password
    }
    DEVICES {
        int id PK
        string ip
        string mac
        string hostname
        string status
        datetime last_seen
    }
    ALERTS {
        int id PK
        int device_id FK
        string type
        boolean resolved
        datetime created_at
    }
    AUDIT_LOG {
        int id PK
        string actor
        string action
        datetime timestamp
    }
    TRAFFIC_LOG {
        int id PK
        int device_id FK
        int connection_count
        datetime window_start
    }

    DEVICES ||--o{ ALERTS : triggers
    DEVICES ||--o{ TRAFFIC_LOG : generates
    ADMINS ||--o{ AUDIT_LOG : performs
```
