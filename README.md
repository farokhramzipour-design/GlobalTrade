# Global Trade System (GTS) – Development Document

## 1. Product Overview

### Purpose
Build a Global Trade System to manage:
- International import/export operations
- Buyers, sellers, and intermediaries
- Logistics, customs, and compliance
- Trade finance and settlements

### Target Users
- Importers & exporters
- Trading companies
- Freight forwarders
- Customs brokers
- Banks & trade finance providers
- Government & compliance bodies

## 2. User Roles & Access Control

### Roles
| Role | Description |
| --- | --- |
| Super Admin | Platform owner |
| Company Admin | Importer / Exporter |
| Trade Operator | Day-to-day operations |
| Logistics Partner | Shipping / freight |
| Customs Broker | Clearance agent |
| Financial Partner | Bank / FX provider |
| Buyer | Purchaser |
| Seller | Supplier |

### Permissions
- RBAC + Company-level isolation
- Document-level permissions
- Financial data segregation
