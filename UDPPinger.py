#-----------------------------------------------------
# Title: UDP Pinger Simulation (Server & Client)
# Author: Ömer Efe Dikici
# ID: 63058185488
# Section: 03
# Assignment: 2
# Description: This program simulates a UDP-based ping application using
#              two classes (Servermy and Clientmy) within a single file.
#              The server listens on IP 10.0.0.1 with two available ports
#              (5000 and 9000), validates incoming requests by domain, type,
#              and protocol numbers, and computes the Round Trip Time using
#              a port-based formula. The client (only IP 10.0.0.6 is allowed)
#              sends ping requests through port 9000 to the server's
#              destination port and receives the corresponding RTT or error
#              message.
#-----------------------------------------------------


class Servermy:
    # Initialize server with default socket parameters and IP address
    def __init__(self, domainnumber=4, typenumber=1, protocolnum=1, ipnumber="10.0.0.1"):
        self.domainnumber = domainnumber
        self.typenumber = typenumber
        self.protocolnum = protocolnum
        self.ipnumber = ipnumber

    # Validates the incoming socket parameters (domain, type, protocol)
    def ServerCont(self, domainnumber, typenumber, protocolnum):
        print("Server:Server take the request.")

        # Check each parameter individually and report which one is wrong
        if domainnumber != 4:
            print("Server: domain number is not true")
            return 0
        if typenumber != 1:
            print("Server: type number is not true")
            return 0
        if protocolnum != 1:
            print("Server: protocol number is not true")
            return 0

        # All parameters are valid, server is ready to listen
        print("Server: Server is listening")
        return 1

    # Handles the ping request: validates IP, port, and computes RTT
    def ServerPinger(self, domainnumber, typenumber, protocolnum, ipnumber, portnumber):
        # First validate basic socket parameters
        result = self.ServerCont(domainnumber, typenumber, protocolnum)
        if result == 0:
            return

        # Verify that the destination IP matches the server's IP
        print("Server: The IP address is being checked.")
        if ipnumber != self.ipnumber:
            print("Server: Access denied.")
            return

        # Port 3306 is reserved for MySQL service
        if portnumber == 3306:
            print("Server: Port 3306 is occupied by MySQL server.")
            print("Server: Access denied.")
            return

        # Only ports 5000 and 9000 are available for ping
        if portnumber != 5000 and portnumber != 9000:
            print("Server: Access denied.")
            return

        # Compute RTT using the port-based formula given in the assignment
        x = portnumber / 1000
        RoundTripTime = 10000 / (x ** 2 + 3 * x)

        # Threshold of 100ms decides whether the delay is acceptable
        if RoundTripTime < 100:
            print("Server: Round Trip Time is=" + str(RoundTripTime) + " The value is acceptable.")
        else:
            print("Server: Round Trip Time is=" + str(RoundTripTime) + " The value is too high.")


class Clientmy:
    # Client is bound to a server instance to simulate the connection
    def __init__(self, server):
        self.server = server

    # Validates client parameters and creates the client if all are correct
    def Clientcreat(self, domainnumber, typenumber, protocolnum, Clientip):
        # Same parameter checks as the server side
        if domainnumber != 4:
            print("Client: domain number is not true")
            return
        if typenumber != 1:
            print("Client: type number is not true")
            return
        if protocolnum != 1:
            print("Client: protocol number is not true")
            return

        # Only 10.0.0.6 is available for the client; others are simulated as busy
        if Clientip != "10.0.0.6":
            print("Client: The device is busy")
            return

        # Client successfully created and ready to send ping requests
        print("Client: Client is created")
        print("Client: Client is ready to connection")
        self.Pingrequest(domainnumber, typenumber, protocolnum)

    # Collects ping request parameters from the user and forwards to the server
    def Pingrequest(self, domainnumber, typenumber, protocolnum):
        # Client must use port 9000 to issue a ping request
        clientport = int(input("Client: Enter Client port number:\n"))
        if clientport != 9000:
            print("Client: Error is occurred.")
            return

        # Get the destination server IP and port from the user
        serverip = input("Client:Enter Server IP:\n")
        destport = int(input("Client:Enter Destination Port Number:\n"))

        # Forward the request to the server's ping handler
        self.server.ServerPinger(domainnumber, typenumber, protocolnum, serverip, destport)


# ----------------- Main Program -----------------

# Server is created by default at program startup
server = Servermy()

# Take socket parameters and client IP from the user
domainnumber = int(input("Enter domain number:\n"))
typenumber = int(input("Enter type number:\n"))
protocolnum = int(input("Enter protocol number:\n"))
clientip = input("Enter Client IP number:\n")

# Create the client and start the ping process
client = Clientmy(server)
client.Clientcreat(domainnumber, typenumber, protocolnum, clientip)

# End-of-program message
print("Program closed.")