import net from "node:net";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawn } from "node:child_process";

export function socketPath() {
  if (process.platform === "win32") {
    return "\\\\.\\pipe\\soma";
  }
  const home = process.env.SOMA_HOME || path.join(os.homedir(), ".soma-d");
  return path.join(home, "soma.sock");
}

export function somaBin() {
  if (process.platform === "win32") {
    return path.join(os.homedir(), ".soma-d", "bin", "soma.cmd");
  }
  return path.join(os.homedir(), ".soma-d", "bin", "soma");
}

export function connect(options = {}) {
  const target = options.socketPath || socketPath();
  return new Promise((resolve, reject) => {
    const socket = net.createConnection(target);
    socket.once("connect", () => resolve(socket));
    socket.once("error", reject);
  });
}

function canConnect(target) {
  return new Promise((resolve) => {
    const socket = net.createConnection(target);
    socket.once("connect", () => {
      socket.end();
      resolve(true);
    });
    socket.once("error", () => resolve(false));
  });
}

export async function ensureSoma(options = {}) {
  const target = options.socketPath || socketPath();
  if (await canConnect(target)) {
    return;
  }
  const bin = options.somaBin || somaBin();
  if (!fs.existsSync(bin)) {
    throw new Error(`soma not found at ${bin}. Run the installer first.`);
  }
  const child = spawn(bin, ["serve"], {
    detached: true,
    stdio: "ignore",
  });
  child.unref();
  const timeout = options.timeoutMs || 15000;
  const start = Date.now();
  while (Date.now() - start < timeout) {
    if (await canConnect(target)) {
      return;
    }
    await new Promise((resolve) => setTimeout(resolve, 250));
  }
  throw new Error(`soma did not start within ${timeout}ms`);
}
