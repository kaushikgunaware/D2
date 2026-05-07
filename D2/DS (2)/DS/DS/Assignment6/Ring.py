class RingAlgorithm:
    def __init__(self, processes):
        self.processes = sorted(processes)
        self.ring = self.processes[:]   # copy of processes
        self.coordinator = None

    def is_alive(self, process_id):
        return process_id in self.ring

    def hold_election(self, initiator):
        print(f"Process {initiator} starts election.")

        election_list = [initiator]
        current_index = self.ring.index(initiator)

        while True:
            current_index = (current_index + 1) % len(self.ring)
            next_process = self.ring[current_index]

            if next_process == initiator:
                break

            print(f"Election message from {election_list[-1]} to {next_process}")
            election_list.append(next_process)

        # Select highest ID as coordinator
        winner = max(election_list)
        self.coordinator = winner

        print(f"Process {winner} is elected as the new coordinator.")


# Example usage
if __name__ == "__main__":
    processes = [1, 2, 4, 6]
    ring = RingAlgorithm(processes)
    ring.hold_election(initiator=2)
    

''' time complexity O(n)'''
    
    
'''Ring Election Algorithm

The Ring Algorithm is a distributed system algorithm used to elect a coordinator (leader) among processes arranged in a logical ring structure.

Each process knows only its next neighbor in the ring.

The process with the highest process ID becomes the coordinator.

Explanation of the Code



1. Class Creation
class RingAlgorithm:

This creates a class for implementing the Ring Election Algorithm.

2. Constructor Method
def __init__(self, processes):
    self.processes = sorted(processes)
    self.ring = self.processes[:]
    self.coordinator = None
Purpose
Stores all process IDs in sorted order.
Creates a logical ring.
Initially, no coordinator is selected.

Example:

processes = [1,2,4,6]

Ring becomes:

1 → 2 → 4 → 6 → 1
3. Checking Alive Processes
def is_alive(self, process_id):
    return process_id in self.ring

Checks whether a process is active/alive.

4. Starting Election
def hold_election(self, initiator):

This function starts the election process.

Example:

ring.hold_election(initiator=2)

Process 2 starts election.

5. Election List
election_list = [initiator]

Stores all participating process IDs.

Initially:

[2]
6. Finding Initiator Position
current_index = self.ring.index(initiator)

Finds the position of the initiator in the ring.

For process 2:

index = 1

7. Passing Election Message
while True:

The election message circulates around the ring.

Moving to Next Process
current_index = (current_index + 1) % len(self.ring)

Moves to the next process in circular form.

Getting Next Process
next_process = self.ring[current_index]

Gets the next process in the ring.

Stop Condition
if next_process == initiator:
    break

When the message returns to the initiator, election stops.

Sending Election Message
print(f"Election message from {election_list[-1]} to {next_process}")

Displays message passing.

Example:

2 → 4
4 → 6
6 → 1
1 → 2
Adding Process to Election List
election_list.append(next_process)

Stores participating processes.

Final list:

[2,4,6,1]
8. Selecting Coordinator
winner = max(election_list)

The highest process ID becomes coordinator.

Example:

max([2,4,6,1]) = 6
9. Setting Coordinator
self.coordinator = winner

Coordinator becomes:

6
10. Display Result
print(f"Process {winner} is elected as the new coordinator.")

Output:

Process 6 is elected as the new coordinator.
Complete Execution Flow

Processes:

1, 2, 4, 6

Initiator:

2

Election Flow:

2 → 4
4 → 6
6 → 1
1 → 2

Coordinator:

6'''