import { beforeEach, describe, expect, it } from "vitest";
import request from "supertest";
import type { Express } from "express";
import { createApp } from "../src/app.js";

const item = { sku: "SKU-1", name: "Mug", quantity: 1, unitPrice: 12.5 };

describe("Order API", () => {
  let app: Express;
  beforeEach(() => {
    app = createApp();
  });

  const create = () => request(app).post("/orders").send({ lineItems: [item] });

  it("[T4FE428B-1] exposes a health endpoint for the order management service", async () => {
    const res = await request(app).get("/health");
    expect(res.status).toBe(200);
    expect(res.body).toEqual({ status: "ok" });
  });

  it("[T4FE428B-2][TC9FA9A2-3] POST /orders returns 201 and the order is retrievable by ID with status", async () => {
    const created = await create();
    expect(created.status).toBe(201);
    expect(created.body.id).toEqual(expect.any(String));
    const fetched = await request(app).get(`/orders/${created.body.id}`);
    expect(fetched.status).toBe(200);
    expect(fetched.body).toEqual(created.body);
    expect(fetched.body.status).toBe("pending");
  });

  it("[TC9FA9A2-2] two created orders get different IDs", async () => {
    const a = await create();
    const b = await create();
    expect(a.body.id).not.toBe(b.body.id);
  });

  it("[T4FE428B-2] returns 400 for empty line items and malformed JSON", async () => {
    const res = await request(app).post("/orders").send({ lineItems: [] });
    expect(res.status).toBe(400);
    expect(res.body.error).toMatch(/lineItems/);
    const bad = await request(app).post("/orders").set("Content-Type", "application/json").send("{oops");
    expect(bad.status).toBe(400);
  });

  it("[T4FE428B-2] returns 404 for unknown order", async () => {
    const res = await request(app).get("/orders/does-not-exist");
    expect(res.status).toBe(404);
  });

  it("[T4FE428B-3] POST /orders/:id/status records the change on the order", async () => {
    const { body } = await create();
    const res = await request(app).post(`/orders/${body.id}/status`).send({ status: "paid" });
    expect(res.status).toBe(200);
    const fetched = await request(app).get(`/orders/${body.id}`);
    expect(fetched.body.status).toBe("paid");
    expect(fetched.body.statusHistory.at(-1)).toMatchObject({ from: "pending", to: "paid" });
  });

  it("[T4FE428B-3] invalid transition returns 409, unknown status 400", async () => {
    const { body } = await create();
    expect((await request(app).post(`/orders/${body.id}/status`).send({ status: "delivered" })).status).toBe(409);
    expect((await request(app).post(`/orders/${body.id}/status`).send({ status: "lost" })).status).toBe(400);
  });

  it("[T4FE428B-4] cancel works for pending/paid and returns 409 for shipped/delivered", async () => {
    const pending = (await create()).body;
    expect((await request(app).post(`/orders/${pending.id}/cancel`)).body.status).toBe("cancelled");

    const paid = (await create()).body;
    await request(app).post(`/orders/${paid.id}/status`).send({ status: "paid" });
    expect((await request(app).post(`/orders/${paid.id}/cancel`)).status).toBe(200);

    const shipped = (await create()).body;
    for (const s of ["paid", "shipped"]) await request(app).post(`/orders/${shipped.id}/status`).send({ status: s });
    const rejected = await request(app).post(`/orders/${shipped.id}/cancel`);
    expect(rejected.status).toBe(409);
    expect(rejected.body.error).toMatch(/cannot cancel/i);

    await request(app).post(`/orders/${shipped.id}/status`).send({ status: "delivered" });
    expect((await request(app).post(`/orders/${shipped.id}/cancel`)).status).toBe(409);
  });

  it("[T4FE428B-5] GET /orders?status= returns only orders with that status", async () => {
    const a = (await create()).body;
    await create();
    await request(app).post(`/orders/${a.id}/status`).send({ status: "paid" });
    const res = await request(app).get("/orders?status=paid");
    expect(res.status).toBe(200);
    expect(res.body).toHaveLength(1);
    expect(res.body[0].id).toBe(a.id);
    expect((await request(app).get("/orders")).body).toHaveLength(2);
  });

  it("[T4FE428B-5] date filters work and invalid filters return 400", async () => {
    await create();
    const future = new Date(Date.now() + 86_400_000).toISOString();
    const past = new Date(Date.now() - 86_400_000).toISOString();
    expect((await request(app).get(`/orders?createdFrom=${future}`)).body).toHaveLength(0);
    expect((await request(app).get(`/orders?createdFrom=${past}&createdTo=${future}`)).body).toHaveLength(1);
    expect((await request(app).get("/orders?status=nope")).status).toBe(400);
    expect((await request(app).get("/orders?createdFrom=notadate")).status).toBe(400);
  });
});
