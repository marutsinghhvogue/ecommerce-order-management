export const ORDER_STATUSES = ["pending", "paid", "shipped", "delivered", "cancelled"] as const;
export type OrderStatus = (typeof ORDER_STATUSES)[number];

export interface LineItem {
  sku: string;
  name: string;
  quantity: number;
  unitPrice: number;
}

export interface StatusChange {
  from: OrderStatus | null;
  to: OrderStatus;
  at: string;
}

export interface Order {
  id: string;
  lineItems: LineItem[];
  total: number;
  status: OrderStatus;
  statusHistory: StatusChange[];
  createdAt: string;
}

/** Allowed transitions: pending -> paid -> shipped -> delivered; cancel only from pending or paid. */
export const ALLOWED_TRANSITIONS: Record<OrderStatus, readonly OrderStatus[]> = {
  pending: ["paid", "cancelled"],
  paid: ["shipped", "cancelled"],
  shipped: ["delivered"],
  delivered: [],
  cancelled: [],
};

export function isOrderStatus(value: unknown): value is OrderStatus {
  return typeof value === "string" && (ORDER_STATUSES as readonly string[]).includes(value);
}

export function canTransition(from: OrderStatus, to: OrderStatus): boolean {
  return ALLOWED_TRANSITIONS[from].includes(to);
}
