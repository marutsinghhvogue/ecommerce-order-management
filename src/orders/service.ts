import { randomUUID } from "node:crypto";
import { canTransition, isOrderStatus, ORDER_STATUSES, type LineItem, type Order, type OrderStatus } from "./model.js";
import { InvalidTransitionError, NotFoundError, ValidationError } from "./errors.js";
import type { OrderRepository } from "./repository.js";

export interface CreateOrderInput {
  lineItems: unknown;
}

export interface ListOrdersFilter {
  status?: OrderStatus;
  createdFrom?: Date;
  createdTo?: Date;
}

export class OrderService {
  constructor(
    private readonly repo: OrderRepository,
    private readonly now: () => Date = () => new Date(),
  ) {}

  createOrder(input: CreateOrderInput): Order {
    const lineItems = validateLineItems(input?.lineItems);
    const createdAt = this.now().toISOString();
    const total = round2(lineItems.reduce((sum, li) => sum + li.quantity * li.unitPrice, 0));
    const order: Order = {
      id: randomUUID(),
      lineItems,
      total,
      status: "pending",
      statusHistory: [{ from: null, to: "pending", at: createdAt }],
      createdAt,
    };
    this.repo.save(order);
    return order;
  }

  getOrder(id: string): Order {
    const order = this.repo.getById(id);
    if (!order) throw new NotFoundError(`Order ${id} not found`);
    return order;
  }

  changeStatus(id: string, to: unknown): Order {
    if (!isOrderStatus(to)) {
      throw new ValidationError(`status must be one of: ${ORDER_STATUSES.join(", ")}`);
    }
    const order = this.getOrder(id);
    if (!canTransition(order.status, to)) {
      throw new InvalidTransitionError(`Cannot change order status from ${order.status} to ${to}`);
    }
    order.statusHistory.push({ from: order.status, to, at: this.now().toISOString() });
    order.status = to;
    this.repo.save(order);
    return order;
  }

  cancelOrder(id: string): Order {
    const order = this.getOrder(id);
    if (!canTransition(order.status, "cancelled")) {
      throw new InvalidTransitionError(
        `Cannot cancel order in status ${order.status}; only pending or paid orders can be cancelled`,
      );
    }
    return this.changeStatus(id, "cancelled");
  }

  listOrders(filter: ListOrdersFilter = {}): Order[] {
    const from = filter.createdFrom?.getTime();
    const to = filter.createdTo?.getTime();
    return this.repo
      .list()
      .filter((o) => (filter.status ? o.status === filter.status : true))
      .filter((o) => {
        const t = Date.parse(o.createdAt);
        return (from === undefined || t >= from) && (to === undefined || t <= to);
      })
      .sort((a, b) => a.createdAt.localeCompare(b.createdAt));
  }
}

function validateLineItems(raw: unknown): LineItem[] {
  if (!Array.isArray(raw) || raw.length === 0) {
    throw new ValidationError("lineItems must be a non-empty array");
  }
  return raw.map((item, i) => {
    if (typeof item !== "object" || item === null) {
      throw new ValidationError(`lineItems[${i}] must be an object`);
    }
    const { sku, name, quantity, unitPrice } = item as Record<string, unknown>;
    if (typeof sku !== "string" || sku.trim() === "") {
      throw new ValidationError(`lineItems[${i}].sku must be a non-empty string`);
    }
    if (typeof name !== "string" || name.trim() === "") {
      throw new ValidationError(`lineItems[${i}].name must be a non-empty string`);
    }
    if (typeof quantity !== "number" || !Number.isInteger(quantity) || quantity <= 0) {
      throw new ValidationError(`lineItems[${i}].quantity must be a positive integer`);
    }
    if (typeof unitPrice !== "number" || !Number.isFinite(unitPrice) || unitPrice < 0) {
      throw new ValidationError(`lineItems[${i}].unitPrice must be a number >= 0`);
    }
    return { sku, name, quantity, unitPrice };
  });
}

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}
