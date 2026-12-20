# 03 — Diagrama de clases / dominio

Modelo conceptual alineado con el MER y las reglas de concurrencia/bloqueo del MVP.

```mermaid
classDiagram
    direction TB

    class User {
        +int id
        +string name
        +string email
        +UserRole role
        +bool is_active
        +int assigned_sac_id
    }

    class Zone {
        +int id
        +string code
        +string name
        +string notes
    }

    class Client {
        +int id
        +string legal_name
        +string trade_name
        +string address
        +float lat
        +float lng
        +ClientStatus status
        +int version
        +int locked_by
        +datetime locked_at
        +int reviewed_by
        +ReviewerRole reviewed_by_role
        +datetime reviewed_at
        +approve(reviewer, role, expected_version)
        +reject(reviewer, role, reason, expected_version)
    }

    class DeliveryWindow {
        +int id
        +int weekday
        +time start_time
        +time end_time
        +int service_minutes
    }

    class Route {
        +int id
        +date date
        +RouteStatus status
        +freezeForLoading()
        +registerLateException(stop)
        +closeRoute()
    }

    class RouteStop {
        +int id
        +int sequence_order
        +bool is_urgent_proposed
        +bool is_urgent_confirmed
        +bool is_provisional
        +bool is_late_exception
        +datetime eta
    }

    class DeliveryEvent {
        +int id
        +EventKind kind
        +string comment
        +string photo_url
        +NotificationStatus email_status
        +datetime created_at
    }

    User "1" --> "0..*" User : assigned_sac_id
    Zone "1" --> "0..*" Client : groups
    User "1" --> "0..*" Client : assigned_commercial
    User "1" --> "0..*" Client : created_by
    User "1" --> "0..*" Client : reviewed_by
    Client "1" --> "0..*" DeliveryWindow : has
    User "1" --> "0..*" Route : drives
    Route "1" *-- "0..*" RouteStop : contains
    Client "1" --> "0..*" RouteStop : referenced_in
    RouteStop "1" --> "0..*" DeliveryEvent : records
    User "1" --> "0..*" DeliveryEvent : reported_by