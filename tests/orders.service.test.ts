import { describe, expect, it } from "vitest";
import { InMemoryOrderRepository } from "../src/orders/repository.js";
import { OrderService } from "../src/orders/service.js";
import { InvalidTransitionError, NotFoundError, ValidationError } from "../src/orders/errors.js";

const item = { sku: "SKU-1", name: "T-shirt", quantity: 2, unitPrice: 9.99 };

function makeService(times: string[] = []) {
  let i = 0;
  const now = () => (times.length ? new Date(times[Math.min(i++, times.length - 1)]) : new Date());
  return new OrderService(new InMemoryOrderRepository(), now);
}

describe("OrderService", () => {
  it("[T4FE428B-2] creates an order with a line item, stores it and retrieves it by ID", () => {
    const svc = makeService();
    const created = svc.createOrder({ lineItems: [item] });
    const fetched = svc.getOrder(created.id);
    expect(fetched).toEqual(created);
    expect(fetched.lineItems).toEqual([item]);
    expect(fetched.total).toBe(19.98);
  });

  it("[T4FE428B-2] rejects an order with no line items", () => {
    const svc = makeService();
    expect(() => svc.createOrder({ lineItems: [] })).toThrow(ValidationError);
    expect(() => svc.createOrder({ lineItems: undefined })).toThrow(ValidationError);
  });

  it("[T4FE428B-2] rejects invalid quantity and price", () => {
    const svc = makeService();
    expect(() => svc.createOrder({ lineItems: [{ ...item, quantity: 0 }] })).toThrow(ValidationError);
    expect(() => svc.createOrder({ lineItems: [{ ...item, unitPrice: -1 }] })).toThrow(ValidationError);
  });

  it("[T4FE428B-2] throws NotFound for an unknown ID", () => {
    expect(() => makeService().getOrder("missing")).toThrow(NotFoundError);
  });

  it("[TC9FA9A2-2] gives two orders distinct IDs", () => {
    const svc = makeService();
    const a = svc.createOrder({ lineItems: [item] });
    const b = svc.createOrder({ lineItems: [item] });
    expect(a.id).not.toBe(b.id);
  });

  it("[TC9FA9A2-3] sets status on creation and it can be read back", () => {
    const svc = makeService();
    const created = svc.createOrder({ lineItems: [item] });
    expect(svc.getOrder(created.id).status).toBe("pending");
  });

  it("[T4FE428B-3] records status changes in history and shows the new status", () => {
    const svc = makeService();
    const { id } = svc.createOrder({ lineItems: [item] });
    svc.changeStatus(id, "paid");
    svc.changeStatus(id, "shipped");
    svc.changeStatus(id, "delivered");
    const order = svc.getOrder(id);
    expect(order.status).toBe("delivered");
    expect(order.statusHistory.map((h) => [h.from, h.to])).toEqual([
      [null, "pending"],
      ["pending", "paid"],
      ["paid", "shipped"],
      ["shipped", "delivered"],
    ]);
  });

  it("[T4FE428B-3] rejects skipping or reversing transitions", () => {
    const svc = makeService();
    const { id } = svc.createOrder({ lineItems: [item] });
    expect(() => svc.changeStatus(id, "shipped")).toThrow(InvalidTransitionError);
    svc.changeStatus(id, "paid");
    expect(() => svc.changeStatus(id, "pending")).toThrow(InvalidTransitionError);
    expect(() => svc.changeStatus(id, "bogus")).toThrow(ValidationError);
  });

  it("[T4FE428B-4] cancels pending and paid orders", () => {
    const svc = makeService();
    const a = svc.createOrder({ lineItems: [item] });
    expect(svc.cancelOrder(a.id).status).toBe("cancelled");
    const b = svc.createOrder({ lineItems: [item] });
    svc.changeStatus(b.id, "paid");
    const cancelled = svc.cancelOrder(b.id);
    expect(cancelled.status).toBe("cancelled");
    expect(cancelled.statusHistory.at(-1)).toMatchObject({ from: "paid", to: "cancelled" });
  });

  it("[T4FE428B-4] rejects cancelling shipped or delivered orders", () => {
    const svc = makeService();
    const s = svc.createOrder({ lineItems: [item] });
    svc.changeStatus(s.id, "paid");
    svc.changeStatus(s.id, "shipped");
    expect(() => svc.cancelOrder(s.id)).toThrow(InvalidTransitionError);
    svc.changeStatus(s.id, "delivered");
    expect(() => svc.cancelOrder(s.id)).toThrow(InvalidTransitionError);
    expect(svc.getOrder(s.id).status).toBe("delivered");
  });

  it("[T4FE428B-5] filters by status, returning only matching orders", () => {
    const svc = makeService();
    const a = svc.createOrder({ lineItems: [item] });
    const b = svc.createOrder({ lineItems: [item] });
    svc.createOrder({ lineItems: [item] });
    svc.changeStatus(a.id, "paid");
    svc.changeStatus(b.id, "paid");
    const paid = svc.listOrders({ status: "paid" });
    expect(paid.map((o) => o.id).sort()).toEqual([a.id, b.id].sort());
    expect(paid.every((o) => o.status === "paid")).toBe(true);
    expect(svc.listOrders({ status: "pending" })).toHaveLength(1);
    expect(svc.listOrders()).toHaveLength(3);
  });

  it("[T4FE428B-5] filters by creation date range", () => {
    const svc = makeService(["2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z", "2026-03-01T00:00:00Z"]);
    svc.createOrder({ lineItems: [item] });
    const feb = svc.createOrder({ lineItems: [item] });
    svc.createOrder({ lineItems: [item] });
    const result = svc.listOrders({
      createdFrom: new Date("2026-01-15T00:00:00Z"),
      createdTo: new Date("2026-02-15T00:00:00Z"),
    });
    expect(result.map((o) => o.id)).toEqual([feb.id]);
  });
});
