# Vivarium SDK

The vivarium SDK connects a vivarium (any app) to the soma.

## Install

```
npm install vivarium
```

## Use

```javascript
import { createClient } from "vivarium";

const client = await createClient();

const status = await client.status();
console.log(status);

const result = await client.echo({ hello: "world" });
console.log(result);

client.disconnect();
```

## API

- `createClient(options)`: connect to the soma. If the soma is not running, it starts it.
- `client.discover()`: returns the soma's capabilities.
- `client.status()`: returns the soma's status.
- `client.ping()`: returns a pong.
- `client.echo(payload)`: returns the payload.
- `client.task(durationMs, name)`: starts a simulated task. Used to test the busy exemption.
- `client.on(event, handler)`: listens for soma events.
- `client.disconnect()`: disconnects from the soma.

## Options

- `options.socketPath`: override the socket path.
- `options.somaBin`: override the soma binary path.
- `options.timeoutMs`: the wake-up timeout in milliseconds. Default 15000.
