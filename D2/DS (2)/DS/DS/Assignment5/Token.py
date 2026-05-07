import threading
import time
import random

class TokenRing:
    def __init__(self, num_processes):
        self.num_processes = num_processes
        self.token = True  # Token initially with process 0
        self.current_holder = 0
        self.lock = threading.Lock()
        self.running = True

    def critical_section(self, process_id):
        print(f"Process {process_id} ENTERING critical section.")
        time.sleep(random.uniform(1, 2))  # Simulate work
        print(f"Process {process_id} EXITING critical section.")

    def request_token(self, process_id):
        while self.running:
            with self.lock:
                if self.current_holder == process_id and self.token:
                    self.critical_section(process_id)
                    self.token = False  # Release token
                    self.current_holder = (process_id + 1) % self.num_processes
                    self.token = True
            time.sleep(1)

    def start(self):
        threads = []
        for i in range(self.num_processes):
            t = threading.Thread(target=self.request_token, args=(i,))
            threads.append(t)
            t.start()

        try:
            while True:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.running = False
            print("\nStopping simulation...")
            for t in threads:
                t.join()

if __name__ == "__main__":
    ring = TokenRing(num_processes=5)
    ring.start()
    
    
''' working of the code
Token Starts at Process 0
          ↓
Process 0 Enters Critical Section
          ↓
Token Passed to Process 1
          ↓
Process 1 Enters Critical Section
          ↓
Token Passed to Process 2
          ↓

          ↓
Token Circulates Continuously



| Concept              | Explanation                                |
| -------------------- | ------------------------------------------ |
| Mutual Exclusion     | Only one process accesses critical section |
| Token Ring Algorithm | Token circulates among processes           |
| Critical Section     | Shared resource area                       |
| Token                | Permission to enter CS                     |
| Threading            | Simulates multiple processes               |
| Lock                 | Prevents race condition                    |
| Ring Topology        | Processes arranged in circular order       |



Code Explanation


Import Modules
import threading
import time
import random
Explanation
Module	Purpose
threading=	Creates multiple processes (threads)
time	=Adds delay/sleep
random	=Generates random execution time


Create TokenRing Class
class TokenRing:
Explanation

Defines a class representing the Token Ring system.

The class manages:

processes
token passing
critical section access
Constructor
def __init__(self, num_processes):
Explanation

Constructor initializes the token ring system.

num_processes = total number of processes in ring.

Store Number of Processes
self.num_processes = num_processes
Explanation

Stores total number of processes.

Example:

5

means:

P0 → P1 → P2 → P3 → P4
Token Initialization
self.token = True
Explanation

Represents availability of token.

True → token exists
Only token holder can enter critical section

Initially token is available.

Current Token Holder
self.current_holder = 0
Explanation

Initially process 0 holds the token.

So:

Process 0 can enter critical section first.
Lock Object
self.lock = threading.Lock()
Explanation

Provides synchronization between threads.

Purpose

Prevents race conditions.

Only one thread can access shared variables at a time.

Running Flag
self.running = True
Explanation

Controls execution of simulation.

True → simulation runs
False → simulation stops
Critical Section Function
def critical_section(self, process_id):
Explanation

Represents shared resource access.

Only token holder can execute this function.

Enter Critical Section
print(f"Process {process_id} ENTERING critical section.")
Explanation

Displays process entering critical section.

Simulate Work
time.sleep(random.uniform(1, 2))
Explanation

Simulates process doing work inside critical section.

random.uniform(1, 2)

Generates random delay between:

1 second
2 seconds
Exit Critical Section
print(f"Process {process_id} EXITING critical section.")
Explanation

Displays process leaving critical section.

Request Token Function
def request_token(self, process_id):
Explanation

Each process continuously waits for token.

Continuous Loop
while self.running:
Explanation

Process keeps running until simulation stops.

Lock Critical Region
with self.lock:
Explanation

Ensures only one thread checks/modifies token at a time.

Check Token Holder
if self.current_holder == process_id and self.token:
Explanation

Condition checks:

Process currently has token
Token is available

Only then process enters critical section.

Execute Critical Section
self.critical_section(process_id)
Explanation

Process accesses shared resource safely.

Release Token
self.token = False
Explanation

Temporarily removes token after use.

Pass Token to Next Process
self.current_holder = (process_id + 1) % self.num_processes
Explanation

Moves token to next process in ring.

Formula

Next Process=(Current Process+1)modn

Example

If:

Current = 4
n = 5

Then:

(4 + 1) mod 5 = 0

Token returns to process 0.

Token Available Again
self.token = True
Explanation

Makes token available for next process.

Delay Between Checks
time.sleep(1)
Explanation

Reduces CPU usage and simulates realistic waiting.

Start Function
def start(self):
Explanation

Starts all process threads.

Thread List
threads = []
Explanation

Stores all process threads.

Create Threads
for i in range(self.num_processes):
Explanation

Creates thread for every process.

Create Thread Object
t = threading.Thread(target=self.request_token, args=(i,))
Explanation

Creates thread running:

request_token(i)

Each thread behaves like separate process.

Store Thread
threads.append(t)
Explanation

Adds thread to list.

Start Thread
t.start()
Explanation

Starts execution of process thread.

Infinite Loop
while True:
    time.sleep(0.1)
Explanation

Keeps main program running continuously.

Keyboard Interrupt
except KeyboardInterrupt:
Explanation

Stops simulation when user presses:

CTRL + C
Stop Simulation
self.running = False
Explanation
Terminates all threads safely.



Stop Message
print("\nStopping simulation...")
Explanation
Displays shutdown message.



Wait for Threads
for t in threads:
    t.join()
Explanation
Waits for all threads to finish before program exits.




Main Block
if __name__ == "__main__":
Explanation
Program starts from here.



Create Token Ring
ring = TokenRing(num_processes=5)
Explanation
Creates token ring with 5 processes.


Start Simulation
ring.start()
Explanation

Begins token passing simulation.'''
