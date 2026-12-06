# Simple Smart-Home Control

## SE239 – Network Programming

### Project Overview

Simple Smart-Home Control is a Python client-server application that allows multiple users to control simulated smart-home devices through a graphical user interface. All clients communicate with a central server using TCP sockets.

### Main Features

- Username login
- Multiple simultaneous client connections
- Light and fan ON/OFF control
- Door locking and unlocking
- Shared device states
- Device status refresh
- Invalid command handling
- Normal and unexpected disconnection handling
- Graphical user interface using Tkinter

### Requirements

- Python 3
- Tkinter
- Python socket and threading libraries

The application runs locally using IP address `127.0.0.1` and port `5000`.

### How to Run

Download or clone the repository and open a terminal in the `Smart-Home-Control/Week8` folder.

**Option 1: Automatic startup**

Run:

    python3 start.py

This starts the server and opens three graphical client windows. Enter a different username in each window and click Connect.

**Option 2: Manual startup**

Start the server:

    python3 server.py

Open three separate terminals in the same folder. In each terminal, run:

    python3 gui_client.py

The original command-line client can also be started using:

    python3 client.py

### Using the Application

1. Enter a unique username and click Connect.
2. Use the device buttons to control the light, fan and door lock.
3. Click Refresh device status to retrieve the latest device states from the server.
4. View confirmations and error messages in the Server messages section.
5. Click Disconnect to safely leave the server.

Device states are stored centrally on the server. Other connected clients can retrieve updated states using
