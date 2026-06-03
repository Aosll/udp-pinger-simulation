# UDP Pinger Simulation (Server & Client)

A pure-Python simulation of a **UDP-based ping application**, developed for the
**CMPE 472 – Computer Networks** course (Programming Assignment 2).

The program models the interaction between a **server** and a **client** without
using any real networking. Instead of opening actual sockets, it *simulates* the
request/response flow: the client sends a ping request, the server validates the
socket parameters (domain, type, protocol), checks the IP and port, and returns
either a computed **Round Trip Time (RTT)** or an error message.

```
            Access Request
   Servermy  <───────────────  Clientmy
            ───────────────>
             Ping or Error Message
```

## Overview

The whole simulation lives inside a single file and is built around two classes:

| Class       | Role                                                                 |
|-------------|----------------------------------------------------------------------|
| `Servermy`  | Listens on IP `10.0.0.1`, validates requests, and computes the RTT.  |
| `Clientmy`  | Bound to the server, validates its own parameters and sends pings.   |

### Server rules (`Servermy`)

- The server is created by default with IP **`10.0.0.1`**.
- A request is accepted only when **domain = 4**, **type = 1**, and **protocol = 1**.
- Two ports are available for pinging: **`5000`** and **`9000`**.
- Port **`3306`** is reserved for the MySQL service and is therefore blocked.
- Any other port results in *Access denied*.

### Client rules (`Clientmy`)

- Only the client IP **`10.0.0.6`** is allowed; any other IP is reported as *busy*.
- The client must issue its request through port **`9000`**.
- Once validated, the client forwards the destination IP and port to the server.

### Round Trip Time formula

For a given port, the RTT (in milliseconds) is calculated as:

```
x   = portnumber / 1000
RTT = 10000 / (x² + 3·x)   ms
```

If the RTT is **lower than 100 ms** the delay is acceptable; otherwise it is too high.

**Worked examples:**

| Port  | x | RTT (ms) | Result        |
|-------|---|----------|---------------|
| 5000  | 5 | 250.00   | Too high      |
| 9000  | 9 | ≈ 92.59  | Acceptable    |

## Requirements

- **Python 3.x** (any recent 3.x release works).
- **No external dependencies.** The program uses only built-in `input()` /
  `print()` calls. As stated in the assignment, no socket library is required —
  this is a code-based *simulation* of the ping application.

## Installation

1. Make sure Python 3 is installed:

   ```bash
   python3 --version
   ```

   If it is not installed, download it from [python.org](https://www.python.org/downloads/)
   or use your system's package manager.

2. Clone this repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

That's it — there is nothing to `pip install`.

## Usage

Run the program from the terminal:

```bash
python3 UDPPinger.py
```

You will be prompted for the socket parameters and the client IP. To get a
successful ping, use the valid values below.

### Example run (successful ping on port 9000)

```
Enter domain number:
4
Enter type number:
1
Enter protocol number:
1
Enter Client IP number:
10.0.0.6
Client: Client is created
Client: Client is ready to connection
Client: Enter Client port number:
9000
Client:Enter Server IP:
10.0.0.1
Client:Enter Destination Port Number:
9000
Server:Server take the request.
Server: Server is listening
Server: The IP address is being checked.
Server: Round Trip Time is=92.5925925925926 The value is acceptable.
Program closed.
```

### Quick reference of valid inputs

| Prompt                 | Valid value  |
|------------------------|--------------|
| Domain number          | `4`          |
| Type number            | `1`          |
| Protocol number        | `1`          |
| Client IP              | `10.0.0.6`   |
| Client port            | `9000`       |
| Server IP              | `10.0.0.1`   |
| Destination port       | `5000` or `9000` |

## Project Structure

```
.
├── UDPPinger.py   # Server (Servermy) + Client (Clientmy) simulation
└── README.md
```

## Author

**Ömer Efe Dikici**
CMPE 472 – Computer Networks, Programming Assignment 2
