import java.rmi.Naming;
import java.util.Scanner;

public class ArithmeticClient {
    public static void main(String[] args) {
        try {
            ArithmeticService arithmeticService =
                (ArithmeticService) Naming.lookup(
                    "rmi://localhost/ArithmeticService"
                );

            Scanner scanner = new Scanner(System.in);

            System.out.print("Enter the first number: ");
            double num1 = scanner.nextDouble();

            System.out.print("Enter the second number: ");
            double num2 = scanner.nextDouble();

            System.out.println("\nChoose an operation:");
            System.out.println("1. Add");
            System.out.println("2. Subtract");
            System.out.println("3. Multiply");
            System.out.println("4. Divide");
            System.out.print("Enter your choice (1-4): ");
            int choice = scanner.nextInt();

            double result = 0;
            switch (choice) {
                case 1: result = arithmeticService.add(num1, num2); break;
                case 2: result = arithmeticService.subtract(num1, num2); break;
                case 3: result = arithmeticService.multiply(num1, num2); break;
                case 4: result = arithmeticService.divide(num1, num2); break;
                default:
                    System.out.println("Invalid choice");
                    return;
            }

            System.out.println("Result: " + result);
            scanner.close();

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
/*
import java.rmi.Naming;
Imports the Naming class from Java RMI package.
It is used to connect to the remote object available on the RMI server.

import java.util.Scanner;
Imports the Scanner class.
Used for taking input from the user through the keyboard.



Creates a public class named ArithmeticClient.
This class contains the client-side program.


The main() method is the starting point of the Java program.
Program execution begins from here.

try block is used to handle exceptions.
Any error occurring during RMI connection or execution will be caught later.


ArithmeticService arithmeticService =
Explanation:
Declares a reference variable named arithmeticService.
It will store the remote object reference.



(ArithmeticService) Naming.lookup(
    "rmi://localhost/ArithmeticService"
);
Explanation:
Naming.lookup() is used to connect to the RMI server.
"rmi://localhost/ArithmeticService":
localhost means the server is running on the same computer.
ArithmeticService is the registered remote object name.
Type casting (ArithmeticService) converts the returned object into the required interface type.

This line connects the client to the remote arithmetic service.




Scanner scanner = new Scanner(System.in);
Explanation:
Creates a Scanner object.
Used for reading user input from the keyboard.


/*
Overall Working of the Program

The ArithmeticClient program works as the client application in a distributed Java RMI system. First, the client connects to the 
RMI Registry using Naming.lookup() and obtains a reference to the remote object named ArithmeticService. After establishing the 
connection, the program asks the user to enter two numbers and choose an arithmetic operation.

Depending on the user’s choice, the client calls the corresponding remote method such as add(), subtract(), multiply(), or divide()
These methods are not executed locally on the client machine. Instead, the request is sent over the network to the RMI server.
The server performs the required computation and sends the result back to the client. Finally, the client displays the received
result on the screen.

This program demonstrates how Java RMI enables communication between distributed applications without requiring low-level socket
programming.
 */

/*
1. Java RMI

Java RMI (Remote Method Invocation) allows one Java program to invoke methods located on another machine remotely.

2. Client-Server Architecture
Client sends requests.
Server processes requests and returns responses.
3. Remote Object

The actual arithmetic methods are implemented on the server-side object.

4. RMI Registry

Acts like a directory service where remote objects are registered.

5. Stub

A proxy object used by the client to communicate with the remote server.

Advantages of this RMI Client Program
Simple distributed communication.
No need for manual socket programming.
Supports network-based application development.
Easy remote method calling.
Platform independent because Java is portable.
*/