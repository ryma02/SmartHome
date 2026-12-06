# Milestone test notes

Results below come from a scripted run on 127.0.0.1:5000. Re-run each test yourselves and take screenshots before submitting.

## Week 6 – First connection

| Test | Expected result | Actual result |
|---|---|---|
| Start the server and connect one client | Client connects successfully | Not tested |
| Client sends a message | Server displays the client's message | Not tested |
| Server sends a reply | Client displays the server's reply | Not tested |

Evidence to save: screenshot showing the server terminal and client terminal.

## Week 8 – Multiple clients and login

| Test | Expected result | Actual result |
|---|---|---|
| Connect three clients at the same time | All three remain connected | Pass – 3 clients connected, each in its own thread |
| Log in with three different usernames | Each receives `OK LOGIN <username>` | Pass – `OK LOGIN ali`, `OK LOGIN sara`, `OK LOGIN omar` |
| Run `LIST` from a logged-in client | Server returns the device states | Pass – `DEVICES light:OFF fan:ON lock:LOCKED` |
| Change a device from Client 1, then run `LIST` from Client 2 | Client 2 sees the updated shared state | Pass – after `SET light ON` from ali, sara saw `light:ON` |
| Try to log in with a username already in use | Server returns `ERR username_taken` | Pass – `ERR username_taken` |
| Send an invalid command | Server returns an error and stays running | Pass – `ERR invalid_command`, `ERR unknown_device`, `ERR invalid_state`; server kept running |
| Type `QUIT` in one client | That client disconnects; other clients remain connected | Pass – `OK BYE`; other clients could still run `LIST` |
| Send a command before logging in | Server refuses it | Pass – `ERR please_login_first` |
| Close a client suddenly (no QUIT) | Server removes the user and keeps running | Pass – server printed `<user> disconnected.`; same username could log in again |
| Run `USERS` | Server lists online usernames | Pass – `USERS ali omar sara`; after omar quit: `USERS ali sara` |

Evidence to save:
- Server terminal showing three client connections/logins.
- Three client terminals showing successful login.
- Optional extra screenshot showing a device changed by one client and visible to another.
