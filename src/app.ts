import express, { type NextFunction, type Request, type Response } from "express";
import { isOrderStatus, ORDER_STATUSES } from "./orders/model.js";
import { InvalidTransitionError, NotFoundError, ValidationError } from "./orders/errors.js";
import { InMemoryOrderRepository } from "./orders/repository.js";
import { OrderService, type ListOrdersFilter } from "./orders/service.js";

export function createApp(service: OrderService = new OrderService(new InMemoryOrderRepository())) {
  const app = express();
  app.use(express.json());

  app.get("/health", (_req, res) => {
    res.json({ status: "ok" });
  });

  app.post("/orders", (req, res) => {
    res.status(201).json(service.createOrder(req.body ?? {}));
  });

  app.get("/orders", (req, res) => {
    const filter: ListOrdersFilter = {};
    const { status, createdFrom, createdTo } = req.query;
    if (status !== undefined) {
      if (!isOrderStatus(status)) {
        throw new ValidationError(`status must be one of: ${ORDER_STATUSES.join(", ")}`);
      }
      filter.status = status;
    }
    if (createdFrom !== undefined) filter.createdFrom = parseDate(createdFrom, "createdFrom");
    if (createdTo !== undefined) filter.createdTo = parseDate(createdTo, "createdTo");
    res.json(service.listOrders(filter));
  });

  app.get("/orders/:id", (req, res) => {
    res.json(service.getOrder(req.params.id));
  });

  app.post("/orders/:id/status", (req, res) => {
    res.json(service.changeStatus(req.params.id, req.body?.status));
  });

  app.post("/orders/:id/cancel", (req, res) => {
    res.json(service.cancelOrder(req.params.id));
  });

  app.use((_req, res) => {
    res.status(404).json({ error: "Not found" });
  });

  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  app.use((err: unknown, _req: Request, res: Response, _next: NextFunction) => {
    if (err instanceof ValidationError) return res.status(400).json({ error: err.message });
    if (err instanceof NotFoundError) return res.status(404).json({ error: err.message });
    if (err instanceof InvalidTransitionError) return res.status(409).json({ error: err.message });
    if (err instanceof SyntaxError) return res.status(400).json({ error: "Malformed JSON body" });
    console.error(err);
    return res.status(500).json({ error: "Internal server error" });
  });

  return app;
}

function parseDate(value: unknown, field: string): Date {
  const d = typeof value === "string" ? new Date(value) : new Date(NaN);
  if (Number.isNaN(d.getTime())) throw new ValidationError(`${field} must be an ISO-8601 date`);
  return d;
}
