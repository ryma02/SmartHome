# Message Format

Every message is one line of text ending with a newline (`\n`), sent over TCP port 5000.

| Message | Sent by | Meaning | Example |
|---|---|---|---|
| `WELCOME ...` | Server | Sent when a client connects | `WELCOME Send: LOGIN <username>` |
| `LOGIN <username>` | Client | Ask to join with a username | `LOGIN sara` |
| `OK LOGIN <username>` | Server | Login accepted | `OK LOGIN sara` |
| `LIST` | Client | Ask for all device states | `LIST` |
| `DEVICES ...` | Server | Current shared device states | `DEVICES light:OFF fan:ON lock:LOCKED` |
| `SET <device> <state>` | Client | Change a device | `SET light ON` |
| `OK <device> <state>` | Server | Change done | `OK light ON` |
| `QUIT` | Client | Disconnect cleanly | `QUIT` |
| `OK BYE` | Server | Disconnect confirmed | `OK BYE` |
| `ERR <reason>` | Server | Something was wrong | `ERR username_taken` |

## Devices and allowed states

| Device | Allowed states |
|---|---|
| `light` | `ON`, `OFF` |
| `fan` | `ON`, `OFF` |
| `lock` | `LOCKED`, `UNLOCKED` |

## Error messages

| Error | When it happens |
|---|---|
| `ERR please_login_first` | Client sends a command before logging in |
| `ERR username_taken` | Username is already online |
| `ERR unknown_device` | Device name is not light, fan, or lock |
| `ERR invalid_state` | State is not allowed for that device |
| `ERR invalid_command` | Command is not recognized |
| `ERR empty_message` | Client sends an empty line |
