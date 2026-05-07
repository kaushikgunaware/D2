import CalculatorApp.*;
import org.omg.CORBA.*;
import org.omg.CosNaming.*;

public class CalculatorClient {
    public static void main(String args[]) {
        try {
            // Initialize ORB
            ORB orb = ORB.init(args, null);

            // Get reference to Naming Service
            org.omg.CORBA.Object objRef = orb.resolve_initial_references("NameService");
            NamingContextExt ncRef = NamingContextExtHelper.narrow(objRef);

            // Resolve Calculator object
            Calculator calculator = CalculatorHelper.narrow(ncRef.resolve_str("Calculator"));

            // Perform operations
            System.out.println("Addition (10 + 5): " + calculator.add(10, 5));
            System.out.println("Subtraction (10 - 5): " + calculator.subtract(10, 5));
            System.out.println("Multiplication (10 * 5): " + calculator.multiply(10, 5));

            try {
                System.out.println("Division (10 / 2): " + calculator.divide(10, 2));
                System.out.println("Division (10 / 0): " + calculator.divide(10, 0)); // Should raise exception
            } catch (DivisionByZero e) {
                System.out.println("Error: Division by zero is not allowed!");
            }

        } catch (Exception e) {
            System.err.println("Client exception: " + e.getMessage());
            e.printStackTrace();
        }
    }
}



/*

Simple Explanation of the Code
Import Statements
import CalculatorApp.*;
import org.omg.CORBA.*;
import org.omg.CosNaming.*;

These lines import required CORBA libraries and calculator-related classes.

CalculatorApp.* → contains calculator interface and helper classes
CORBA.* → provides ORB and CORBA functions
CosNaming.* → used to access Naming Service


Main Class
public class CalculatorClient {

Defines the client program class.

Main Method
public static void main(String args[]) {

Execution of the program starts here.



Initialize ORB
ORB orb = ORB.init(args, null);

ORB (Object Request Broker) is initialized.

ORB helps the client communicate with the remote server.



Connect to Naming Service
org.omg.CORBA.Object objRef =
orb.resolve_initial_references("NameService");



Gets reference to the CORBA Naming Service.

Naming Service stores remote object names and references.



Convert Object Reference
NamingContextExt ncRef =
NamingContextExtHelper.narrow(objRef);

Converts the generic CORBA object into a Naming Service object.

This process is called narrowing.




Find Calculator Object
Calculator calculator =
CalculatorHelper.narrow(ncRef.resolve_str("Calculator"));

Searches for the remote object named "Calculator" and gets its reference.

Now the client can call calculator methods remotely.




Addition Operation
calculator.add(10, 5)

Calls remote add method.

Output:

15
Subtraction Operation
calculator.subtract(10, 5)

Output:

5
Multiplication Operation
calculator.multiply(10, 5)

Output:

50
Division Operation
calculator.divide(10, 2)

Output:

5
Division by Zero Exception
calculator.divide(10, 0)




This causes division by zero.

The exception is caught using:

catch (DivisionByZero e)

Then it prints:

Error: Division by zero is not allowed!


General Exception Handling
catch (Exception e)

Handles other errors like:

server not running
connection failure
naming service error







Viva / Interview Questions
1. What is CORBA?

A distributed object communication architecture enabling cross-platform communication.

2. What is ORB?

Middleware that handles communication between distributed objects.

3. What is IDL?

Interface Definition Language used to define remote interfaces.

4. What is Naming Service?

A directory service used to locate remote CORBA objects.

5. What is Stub?

Client-side proxy for remote object.

6. What is Skeleton?

Server-side component receiving client requests.

7. Why is narrow() used?

To convert generic CORBA object into specific interface type.

8. What is marshalling?

Converting objects/data into transportable format.
*/