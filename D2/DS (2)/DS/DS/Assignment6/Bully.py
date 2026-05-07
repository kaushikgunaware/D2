class BullyAlgorithm:
    def __init__(self, processes, coordinator=None):
        self.processes = processes  # list of process IDs
        self.coordinator = coordinator or max(processes)

    def is_alive(self, process_id):
        # Simulate which processes are alive
        return process_id in self.processes

    def hold_election(self, initiator):
        print(f"Process {initiator} starts election.")

        higher_processes = [p for p in self.processes if p > initiator]

        if not higher_processes:
            self.coordinator = initiator
            print(f"Process {initiator} becomes the new coordinator.")
        else:
            for p in higher_processes:
                print(f"Process {initiator} sends election message to {p}.")

            responses = [p for p in higher_processes if self.is_alive(p)]

            if responses:
                print(f"Process {initiator} gets responses from: {responses}")

                # Highest alive process takes over
                highest = max(responses)
                self.hold_election(highest)
            else:
                self.coordinator = initiator
                print(f"No higher processes responded. {initiator} becomes coordinator.")


# Example usage
if __name__ == "__main__":
    processes = [1, 2, 3, 5, 6]
    bully = BullyAlgorithm(processes)
    bully.hold_election(initiator=3)
    
    
'''Short and Systematic Explanation of Bully Algorithm Code


1. Class Creation
class BullyAlgorithm:

This creates a class for implementing the Bully Election Algorithm, which is used in distributed systems to select a coordinator (leader).

2. Constructor Method
def __init__(self, processes, coordinator=None):
    self.processes = processes
    self.coordinator = coordinator or max(processes)
processes → List of active process IDs.
coordinator → Current leader process.
If no coordinator is given, the process with the highest ID becomes coordinator automatically.

Example:

processes = [1,2,3,5,6]

Coordinator becomes 6.

3. Checking Active Processes
def is_alive(self, process_id):
    return process_id in self.processes

This function checks whether a process is active/alive.

Returns True if process exists.
Returns False otherwise.
4. Election Process
def hold_election(self, initiator):

This function starts the election when a process detects coordinator failure.

Example:

bully.hold_election(3)

Process 3 starts election.

5. Finding Higher Processes
higher_processes = [p for p in self.processes if p > initiator]

The initiator sends election messages only to processes with higher IDs.

Example:

Initiator = 3
Higher processes = [5,6]
6. If No Higher Process Exists
if not higher_processes:
    self.coordinator = initiator

If no higher-ID process exists:

The initiator becomes the new coordinator.
7. Sending Election Messages
for p in higher_processes:
    print(f"Process {initiator} sends election message to {p}.")

The initiator sends election messages to all higher processes.

Example:

Process 3 sends election message to 5
Process 3 sends election message to 6
8. Receiving Responses
responses = [p for p in higher_processes if self.is_alive(p)]

Checks which higher processes are alive and responding.

Example:

responses = [5,6]
9. Highest Process Takes Control
highest = max(responses)
self.hold_election(highest)

The highest alive process starts a new election.

Eventually, the process with the highest ID becomes coordinator.

10. Main Program
if __name__ == "__main__":

This is the starting point of the program.

processes = [1, 2, 3, 5, 6]
bully = BullyAlgorithm(processes)
bully.hold_election(initiator=3)
Creates processes.
Starts election from process 3.'''



'''Bully Election Algorithm   time complexity   O(n²)

The Bully Algorithm is a distributed system algorithm used to elect a coordinator (leader) among multiple processes.

The process with the highest process ID becomes the coordinator.

Working of Bully Algorithm
Step 1: Detect Coordinator Failure

When a process notices that the coordinator is not responding, it starts an election.

Example:

Processes = 1, 2, 3, 5, 6
Coordinator 6 fails
Process 3 detects the failure
Step 2: Send Election Messages

The initiator process sends ELECTION messages to all processes having higher IDs.

Example:

Process 3 → sends election message to 5 and 6
Step 3: Receive Responses

If higher-ID processes are alive, they reply with an OK message.

Example:

Process 5 replies OK

This means process 3 stops its election because a higher process exists.

Step 4: Higher Process Starts New Election

The higher process now conducts another election by sending messages to processes with IDs higher than itself.

Example:

Process 5 sends election message to 6
Step 5: Highest Process Wins

If no higher process responds, that process becomes the new coordinator.

Example:

Process 5 gets no response from 6
Therefore, process 5 becomes coordinator
Example Flow

Processes:

1, 2, 3, 5, 6

Suppose process 6 crashes.

Election Process
Process 3 starts election
3 → 5,6

5 replies OK
5 starts election
5 → 6

No response from 6
Process 5 becomes coordinator'''