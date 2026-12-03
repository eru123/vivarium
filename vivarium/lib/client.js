import { randomUUID } from "node:crypto";
import { encode, decode, request } from "./protocol.js";
import { connect, ensureSoma } from "./transport.js";

export class VivariumClient {
  constructor(socket) {
    this.socket = socket;
    this.pending = new Map();
    this.handlers = new Map();
    this.buffer = "";
    socket.on("data", (chunk) => this.onData(chunk));
    socket.on("close", () => this.onClose());
    socket.on("error", (error) => this.onError(error));
  }

  onData(chunk) {
    this.buffer += chunk.toString("utf8");
    let index;
    while ((index = this.buffer.indexOf("\n")) !== -1) {
      const line = this.buffer.slice(0, index);
      this.buffer = this.buffer.slice(index + 1);
      if (!line.trim()) continue;
      this.onMessage(decode(line));
    }
  }

  onMessage(message) {
    if (message.type === "response" && message.id) {
      const pending = this.pending.get(message.id);
      if (!pending) return;
      this.pending.delete(message.id);
      if (message.ok) {
        pending.resolve(message.result || {});
      } else {
        pending.reject(new Error(message.error || "unknown error"));
      }
      return;
    }
    if (message.type === "event") {
      const handlers = this.handlers.get(message.event) || [];
      for (const handler of handlers) {
        handler(message.payload || {});
      }
    }
  }

  onClose() {
    this.rejectAll(new Error("connection closed"));
  }

  onError(error) {
    this.rejectAll(error);
  }

  rejectAll(error) {
    for (const [id, pending] of this.pending) {
      this.pending.delete(id);
      pending.reject(error);
    }
  }

  invoke(method, payload = {}) {
    const id = randomUUID();
    const message = request(method, payload, id);
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.socket.write(encode(message));
    });
  }

  on(event, handler) {
    if (!this.handlers.has(event)) {
      this.handlers.set(event, []);
    }
    this.handlers.get(event).push(handler);
  }

  discover() {
    return this.invoke("discover");
  }

  status() {
    return this.invoke("status");
  }

  ping() {
    return this.invoke("ping");
  }

  echo(payload = {}) {
    return this.invoke("echo", payload);
  }

  task(durationMs = 1000, name = "task") {
    return this.invoke("task", { duration_ms: durationMs, name });
  }

  disconnect() {
    this.socket.end();
  }
}

export async function createClient(options = {}) {
  await ensureSoma(options);
  const socket = await connect(options);
  const client = new VivariumClient(socket);
  await client.invoke("wake");
  return client;
}
