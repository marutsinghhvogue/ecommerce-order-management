# Ecommerce Order Management

A small ecommerce order management system: a staff-facing REST API (Node.js + TypeScript + Express) for creating orders, tracking them through their lifecycle, cancelling them and listing/filtering them.

Out of scope: customer storefront, payments processing, authentication.

## Order model

| Field           | Description                                                      |
|-----------------|------------------------------------------------------------------|
| `id`            | UUID, generated on creation and returned in the response         |
| `lineItems`     | At least one `{ sku, name, quantity (integer > 0), unitPrice (>= 0) }` |
| `total`         | Sum of `quantity * unitPrice`, computed                          |
| `status`        | `pending`, `paid`, `shipped`, `delivered` or `cancelled`         |
| `statusHistory` | Every status change: `{ from, to, at }` (first entry is creation)|
| `createdAt`     | ISO-8601 timestamp                                               |

### Status transitions

```
pending ──> paid ──> shipped ──> delivered
   │          │
   └──────────┴──> cancelled
```

Orders can only move forward. They can be cancelled only while `pending` or `paid`. Cancelling a `shipped` or `delivered` order is rejected with `409 Conflict`.

Storage is in memory (`InMemoryOrderRepository`) behind the `OrderRepository` interface, so a database-backed implementation can replace it later. Data is lost when the server restarts.

## API

| Method | Path                     | Body                    | Success | Errors |
|--------|--------------------------|-------------------------|---------|--------|
| GET    | `/health`                |                         | 200     |        |
| POST   | `/orders`                | `{ "lineItems": [...] }`| 201     | 400    |
| GET    | `/orders`                | query: `status`, `createdFrom`, `createdTo` (ISO dates) | 200 | 400 |
| GET    | `/orders/:id`            |                         | 200     | 404    |
| POST   | `/orders/:id/status`     | `{ "status": "paid" }`  | 200     | 400, 404, 409 |
| POST   | `/orders/:id/cancel`     |                         | 200     | 404, 409 |

Errors are JSON: `{ "error": "message" }`. 400 = validation error, 404 = order not found, 409 = transition not allowed.

### Example

```bash
curl -s -X POST localhost:3000/orders -H 'Content-Type: application/json' \
  -d '{"lineItems":[{"sku":"MUG-1","name":"Mug","quantity":2,"unitPrice":12.5}]}'
curl -s -X POST localhost:3000/orders/<id>/status -H 'Content-Type: application/json' -d '{"status":"paid"}'
curl -s -X POST localhost:3000/orders/<id>/cancel
curl -s 'localhost:3000/orders?status=cancelled&createdFrom=2026-01-01'
```

## Run and test

Requires Node.js 20 or newer.

```bash
npm install
npm run dev          # start with tsx on PORT (default 3000)
npm run build && npm start
npm run typecheck
npm test             # Vitest: service and HTTP API tests
```
