# 04 — Diagrama de casos de uso

```mermaid
flowchart LR
    subgraph Actores
        Admin[ADMIN]
        Log[LOGISTICS]
        Sac[SAC]
        Com[COMMERCIAL]
        Drv[DRIVER]
    end

    subgraph Sistema["app-de-rutas MVP"]
        UC_USR["Gestionar usuarios y roles"]
        UC_ASG["Asignar carteras: cliente a comercial y comercial a SAC"]
        UC_CAT["Buscar y autocompletar clientes"]
        UC_NEW["Registrar cliente o pedido PENDING"]
        UC_EDT["Editar ficha y horarios de cliente"]
        UC_ZON["Asignar y editar zonas"]
        UC_VAL["Validar pendiente SAC o Logística con concurrencia"]
        UC_RUT["Crear y ordenar ruta y proponer URGENTE"]
        UC_FRZ["Revisar urgentes y bloquear carga"]
        UC_EXC["Gestionar excepción tardía sin reordenar"]
        UC_OBS["Registrar OBSERVACIÓN sin email"]
        UC_INC["Registrar INCIDENCIA y foto con email"]
        UC_CON["Consultar cartera, rutas e incidencias"]
    end

    Admin --> UC_USR
    Admin --> UC_ASG
    Admin --> UC_ZON

    Log --> UC_CAT
    Log --> UC_NEW
    Log --> UC_EDT
    Log --> UC_ZON
    Log --> UC_VAL
    Log --> UC_FRZ
    Log --> UC_EXC
    Log --> UC_CON

    Sac --> UC_CAT
    Sac --> UC_NEW
    Sac --> UC_EDT
    Sac --> UC_VAL
    Sac --> UC_CON

    Com --> UC_CAT
    Com --> UC_CON

    Drv --> UC_CAT
    Drv --> UC_NEW
    Drv --> UC_RUT
    Drv --> UC_OBS
    Drv --> UC_INC