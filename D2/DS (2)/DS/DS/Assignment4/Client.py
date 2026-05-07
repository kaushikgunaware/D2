import socket
import time

HOST = '127.0.0.1'
PORT = 65432

def client_node(offset):
    local_time = time.time() + offset
    print(f"[Client Offset {offset}] Local time: {local_time:.2f}")

    # Step 1: Create socket and bind to random port
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, 0))
    client_port = s.getsockname()[1]

    # Step 2: Send time + port
    s.connect((HOST, PORT))
    s.send(f"{local_time},{client_port}".encode())
    s.close()

    # Step 3: Listen for adjustment
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.bind((HOST, client_port))
    listener.listen(1)

    conn, _ = listener.accept()
    adjustment = float(conn.recv(1024).decode())

    adjusted_time = local_time + adjustment

    print(f"[Client Offset {offset}] Adjustment received: {adjustment:.2f}")
    print(f"[Client Offset {offset}] Adjusted time: {adjusted_time:.2f}\n")

    conn.close()
    listener.close()


if __name__ == "__main__":
    offset = float(input("Enter clock offset (e.g. 2.5): "))
    client_node(offset)
    
    
'''' working of the code


Client Clock → Add Offset
        ↓
Send Time to Server
        ↓
Server Calculates Average
        ↓
Server Sends Correction
        ↓
Client Adjusts Clock 


Concept	Purpose

Socket Programming=	Communication
TCP Protocol=	Reliable data transfer
Clock Offset=	Simulated time drift
Berkeley Algorithm=	Clock synchronization
Client-Server Model=	Distributed communication



Viva Questions and Answers
1. What is the Berkeley Algorithm?
It is a clock synchronization algorithm used in distributed systems where a master node synchronizes slave clocks by calculating average time offsets.

2. Why is clock synchronization needed?
To maintain:


consistent logs


event ordering


scheduling


coordination between distributed systems



3. What is the role of the master node?
The master:


Collects times from clients


Computes average time


Sends adjustment offsets



4. Why does Berkeley Algorithm send offsets instead of actual time?
Sending offsets avoids abrupt clock changes and allows smoother synchronization.

5. What is clock drift?
Clock drift is the gradual difference between system clocks due to hardware timing variations.

6. What does socket.AF_INET mean?
It specifies IPv4 addressing.

7. What does SOCK_STREAM mean?
It specifies TCP communication.

8. Why is TCP used here?
Because TCP provides:


reliable communication


ordered delivery


error checking



9. Why is port 0 used in bind?
Port 0 lets the operating system automatically choose an available port.

10. What does .encode() do?
Converts string data into bytes for transmission.

11. What does .decode() do?
Converts received bytes back into a string.

12. What is localhost (127.0.0.1)?
It represents the same machine on which the program runs.

13. Why does the client create two sockets?


First socket → send time to server


Second socket → receive adjustment from server



14. What happens if clocks are not synchronized?
Problems may occur in:


distributed databases


event ordering


transaction management


logging systems



15. What are the advantages of Berkeley Algorithm?


Simple implementation


No external clock needed


Reduces average drift



16. What are the disadvantages?


Single point of failure


Depends on master node


Network delay affects accuracy



17. What is RTT in Berkeley Algorithm?
RTT (Round Trip Time) is the communication delay between server and client.

18. How does the algorithm calculate synchronization?
Average Time=T1+T2+T3+⋯+Tnn\text{Average Time} = \frac{T_1 + T_2 + T_3 + \cdots + T_n}{n}Average Time=nT1​+T2​+T3​+⋯+Tn​​
The master calculates average clock time and computes offsets.

19. What is distributed system synchronization?
It is the process of maintaining a common time reference among multiple systems.

20. Difference between Berkeley Algorithm and NTP?
Berkeley Algorithm and NTP are both methods for clock synchronization in distributed systems. Berkeley Algorithm is a simple approach where a master node calculates the average time and sends adjustments to slave nodes.
NTP (Network Time Protocol) is a more sophisticated protocol that uses external UTC sources to synchronize clocks across the internet.



'''


'''
client.py Code Explanation



import socket
import time
Explanation
socket module is used for network communication between client and server.
time module is used to get the current system time.


Host and Port
HOST = '127.0.0.1'
PORT = 65432
Explanation
127.0.0.1 means localhost (same computer).
65432 is the port number used for communication.

The client connects to the server using this IP and port.

Function Definition

def client_node(offset):
Explanation

This function represents a client node in the Berkeley Algorithm.

offset is the artificial clock difference added to simulate clock drift.

Example:

offset = +2.5

means client clock is 2.5 seconds ahead.


Create Local Time

local_time = time.time() + offset

Explanation
time.time() returns current system time in seconds.
Offset is added to simulate unsynchronized clocks.

Example:

Current time = 1000
Offset = +2

Local time = 1002
Print Local Time
print(f"[Client Offset {offset}] Local time: {local_time:.2f}")
Explanation

Displays the client’s local clock before synchronization.

.2f means display only 2 decimal places.

Create Socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
Explanation

Creates a TCP socket.

Parameters
Parameter	Meaning
AF_INET	IPv4 addressing
SOCK_STREAM	TCP protocol
Bind Socket
s.bind((HOST, 0))
Explanation

Binds socket to localhost.

Port 0 means:

OS automatically selects a free port.

Get Client Port
client_port = s.getsockname()[1]
Explanation

Gets the automatically assigned port number.

Example:

50231

This port is later used by server to send adjustment.

Connect to Server
s.connect((HOST, PORT))
Explanation

Creates connection with the server.

Client → Server communication starts here.
Send Time and Port
s.send(f"{local_time},{client_port}".encode())
Explanation

Client sends:

Local clock time
Client port number

Example sent data:

1002.56,50231
.encode()

Converts string into bytes for transmission.

Close Sending Socket
s.close()
Explanation

Closes first socket after sending data.

Create Listener Socket
listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
Explanation

Creates another socket to receive adjustment from server.

Bind Listener
listener.bind((HOST, client_port))
Explanation

Binds listener socket to the same client port.

Start Listening
listener.listen(1)
Explanation

Client waits for server connection.

1 means maximum 1 pending connection.

Accept Connection
conn, _ = listener.accept()
Explanation

Accepts incoming connection from server.

conn → connection object
_ → client address ignored
Receive Adjustment
adjustment = float(conn.recv(1024).decode())
Explanation

Receives synchronization correction from server.

Steps
recv(1024) → receives data
.decode() → bytes to string
float() → converts to decimal number

Example:

-1.25

means reduce clock by 1.25 seconds.

Adjust Clock
adjusted_time = local_time + adjustment
Explanation

Corrected synchronized time is calculated.

Formula

Adjusted Time=Local Time+Adjustment

Example:

Local time = 1002
Adjustment = -2

Adjusted time = 1000
Print Final Result
print(f"[Client Offset {offset}] Adjustment received: {adjustment:.2f}")
print(f"[Client Offset {offset}] Adjusted time: {adjusted_time:.2f}\n")
Explanation

Displays:

received correction
synchronized time
Close Connections
conn.close()
listener.close()
Explanation

Closes sockets and frees resources.

Main Block
if __name__ == "__main__":
Explanation

Ensures program runs only when executed directly.

User Input
offset = float(input("Enter clock offset (e.g. 2.5): "))
Explanation

Takes clock drift value from user.

Example:

2.5
Call Function
client_node(offset)
Explanation

Starts the client node with given offset.'''


