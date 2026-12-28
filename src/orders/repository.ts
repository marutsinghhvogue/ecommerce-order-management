import type { Order } from "./model.js";

export interface OrderRepository {
  save(order: Order): void;
  getById(id: string): Order | undefined;
  list(): Order[];
}

/** In-memory store. Returns deep copies so callers cannot mutate stored state. */
export class InMemoryOrderRepository implements OrderRepository {
  private readonly orders = new Map<string, Order>();

  save(order: Order): void {
    this.orders.set(order.id, structuredClone(order));
  }

  getById(id: string): Order | undefined {
    const order = this.orders.get(id);
    return order ? structuredClone(order) : undefined;
  }

  list(): Order[] {
    return [...this.orders.values()].map((o) => structuredClone(o));
  }
}
