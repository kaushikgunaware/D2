#include <mpi.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char* argv[]) {
    int rank, size, N = 16;
    int *array = NULL;   // ✅ FIX
    int local_sum = 0, total_sum = 0;
    
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    int elements_per_proc = N / size;
    int *sub_array = (int*)malloc(elements_per_proc * sizeof(int));

    if (rank == 0) {
        array = (int*)malloc(N * sizeof(int));   // ✅ allocate

        for (int i = 0; i < N; i++) {
            array[i] = i + 1;
        }
    }

    MPI_Scatter(array, elements_per_proc, MPI_INT,
                sub_array, elements_per_proc, MPI_INT,
                0, MPI_COMM_WORLD);

    for (int i = 0; i < elements_per_proc; i++) {
        local_sum += sub_array[i];
    }

    printf("Processor %d - Partial Sum: %d\n", rank, local_sum);

    MPI_Reduce(&local_sum, &total_sum, 1, MPI_INT,
               MPI_SUM, 0, MPI_COMM_WORLD);

    if (rank == 0) {
        printf("Total Sum: %d\n", total_sum);
        free(array);   // ✅ free memory
    }

    free(sub_array);
    MPI_Finalize();
    return 0;
}
/*  working flow of the program:


Initialize MPI
       ↓
Get process rank and size
       ↓
Create array in process 0
       ↓
Scatter array to all processes
       ↓
Each process calculates local sum
       ↓
Reduce all local sums into total sum
       ↓
Print final result
       ↓
Finalize MPI
*/


/*  MPI Parallel Sum Program – Explanation

This program uses MPI (Message Passing Interface) to calculate the sum of an array in parallel using multiple processors.

1. Header Files
#include <mpi.h>
#include <stdio.h>
#include <stdlib.h>
Explanation
mpi.h → Contains MPI functions.
stdio.h → Used for input/output functions like printf().
stdlib.h → Used for dynamic memory allocation (malloc, free).


2. Main Function
int main(int argc, char* argv[])
Explanation
Entry point of the program.
argc and argv are used by MPI during initialization.


3. Variable Declaration
int rank, size, N = 16;
int *array = NULL;
int local_sum = 0, total_sum = 0;
Explanation
rank → ID of each processor/process.
size → Total number of processes.
N = 16 → Total elements in the array.
array → Main array (created only by process 0).
local_sum → Sum calculated by each process.
total_sum → Final sum after combining all local sums.


4. MPI Initialization
MPI_Init(&argc, &argv);
Explanation

Initializes the MPI execution environment.

Every MPI program must start with MPI_Init().

5. Get Rank and Size
MPI_Comm_rank(MPI_COMM_WORLD, &rank);
MPI_Comm_size(MPI_COMM_WORLD, &size);
Explanation
MPI_Comm_rank() → Gives process ID.
MPI_Comm_size() → Gives total number of processes.

Example:
If 4 processes are running:

Process	Rank
P0	0
P1	1
P2	2
P3	3


6. Elements Per Process
int elements_per_proc = N / size;
Explanation

Divides array equally among processes.

Example:

N = 16
size = 4

Each process gets:

16 / 4 = 4 elements
7. Allocate Memory for Sub-array
int *sub_array = (int*)malloc(elements_per_proc * sizeof(int));
Explanation

Each process allocates memory to store its portion of the array.

8. Root Process Creates Array
if (rank == 0) {
    array = (int*)malloc(N * sizeof(int));

    for (int i = 0; i < N; i++) {
        array[i] = i + 1;
    }
}
Explanation

Only process 0:

Allocates memory for full array.
Stores numbers 1 to 16.

Array becomes:

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16


9. Scatter Operation
MPI_Scatter(array, elements_per_proc, MPI_INT,
            sub_array, elements_per_proc, MPI_INT,
            0, MPI_COMM_WORLD);
Explanation

MPI_Scatter() distributes array parts to all processes.

Example with 4 processes:

Process	Elements Received
P0	1 2 3 4
P1	5 6 7 8
P2	9 10 11 12
P3	13 14 15 16
10. Local Sum Calculation
for (int i = 0; i < elements_per_proc; i++) {
    local_sum += sub_array[i];
}
Explanation

Each process calculates sum of its own elements.

Example:

Process	Local Sum
P0	10
P1	26
P2	42
P3	58
11. Print Partial Sum
printf("Processor %d - Partial Sum: %d\n", rank, local_sum);
Explanation

Displays partial sum calculated by each processor.

12. Reduce Operation
MPI_Reduce(&local_sum, &total_sum, 1, MPI_INT,
           MPI_SUM, 0, MPI_COMM_WORLD);
Explanation

MPI_Reduce() combines all local sums into one final sum.

Operation used:

MPI_SUM

Final calculation:

10 + 26 + 42 + 58 = 136

Stored in process 0.

13. Print Final Sum
if (rank == 0) {
    printf("Total Sum: %d\n", total_sum);
}
Explanation

Only root process prints final result.

Output:

Total Sum: 136
14. Free Memory
free(array);
free(sub_array);
Explanation

Releases dynamically allocated memory.

15. Finalize MPI
MPI_Finalize();
Explanation

Ends MPI environment.

Every MPI program must end with MPI_Finalize().




Viva Questions and Answers
1. What is MPI?

MPI (Message Passing Interface) is a library used for parallel programming and communication between processes.

2. Why is MPI used?

MPI is used to:

Improve performance
Execute tasks in parallel
Handle large computations efficiently
3. What is MPI_Init()?

It initializes the MPI environment.

4. What is rank in MPI?

Rank is the unique ID assigned to each process.

5. What is MPI_Comm_size()?

It returns the total number of processes.

6. What is MPI_Scatter()?

It distributes data from one process to all other processes.

7. What is MPI_Reduce()?

It combines results from all processes into a single result.

8. What is the role of process 0?

Process 0 acts as the root/master process.

9. Why use dynamic memory allocation?

To allocate memory during runtime according to requirements.


10. What happens if N is not divisible by number of processes?

Some elements may remain unprocessed unless handled separately.


11. Difference between Scatter and Broadcast?
Scatter and 	Broadcast
scatter- Sends different data	
brodcast- Sends same data



12. What is parallel computing?

Executing multiple tasks simultaneously using multiple processors.



13. Why is MPI_Finalize() important?

It safely terminates MPI execution.



14. What is communicator in MPI?

A communicator defines a group of processes that can communicate.

Example:

MPI_COMM_WORLD


15. What are advantages of MPI?
High performance
Scalability
Efficient communication
Portable across systems
Important Viva Points
Why array = NULL initially?
int *array = NULL;

Prevents garbage pointer access before memory allocation.

Why only rank 0 allocates array?

Because only root process needs full array for scattering.

Why use malloc()?

Because array size may depend on runtime conditions.

Time Complexity

Sequential Sum:

O(N)

Parallel Sum:

O(N / P)

Where:

N = total elements
P = number of processors






*/