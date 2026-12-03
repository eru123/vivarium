import { randomUUID } from "node:crypto";

export function encode(message) {
  return JSON.stringify(message) + "\n";
}

export function decode(line) {
  return JSON.parse(line);
}

export function request(method, payload = {}, id = randomUUID()) {
  return { id, type: "request", method, payload };
}
