import CalculatorApp.*;
import org.omg.CORBA.*;
import org.omg.CosNaming.*;
import org.omg.PortableServer.*;

class CalculatorImpl extends CalculatorPOA {
    private ORB orb;

    public void setORB(ORB orb_val) {
        orb = orb_val;
    }

    public float add(float a, float b) {
        return a + b;
    }

    public float subtract(float a, float b) {
        return a - b;
    }

    public float multiply(float a, float b) {
        return a * b;
    }

    public float divide(float a, float b) throws DivisionByZero {
        if (b == 0) throw new DivisionByZero();
        return a / b;
    }
}

public class CalculatorServer {
    public static void main(String args[]) {
        try {
            // Initialize ORB
            ORB orb = ORB.init(args, null);
            
            // Get reference to RootPOA and activate POA Manager
            POA rootpoa = POAHelper.narrow(orb.resolve_initial_references("RootPOA"));
            rootpoa.the_POAManager().activate();

            // Create servant and register it with ORB
            CalculatorImpl calculator = new CalculatorImpl();
            calculator.setORB(orb);
            org.omg.CORBA.Object ref = rootpoa.servant_to_reference(calculator);
            Calculator href = CalculatorHelper.narrow(ref);

            // Bind object to Naming Service
            org.omg.CORBA.Object objRef = orb.resolve_initial_references("NameService");
            NamingContextExt ncRef = NamingContextExtHelper.narrow(objRef);
            NameComponent path[] = ncRef.to_name("Calculator");
            ncRef.rebind(path, href);

            System.out.println("Calculator Server is running...");
            orb.run();
        } catch (Exception e) {
            System.err.println("Server exception: " + e.getMessage());
            e.printStackTrace();
        }
    }
}

/*
This CalculatorServer.java file is the CORBA Server Application.
It creates the calculator object, registers it with the Naming Service, and waits for client requests.

Simple Explanation of the Code
Import Statements
import CalculatorApp.*;
import org.omg.CORBA.*;
import org.omg.CosNaming.*;
import org.omg.PortableServer.*;

These import required CORBA libraries.

CalculatorApp.* → generated calculator classes
CORBA.* → ORB functions
CosNaming.* → Naming Service
PortableServer.* → POA classes



Calculator Implementation Class
class CalculatorImpl extends CalculatorPOA {

This class provides actual implementation of calculator methods.
CalculatorPOA is generated from IDL.
The server class extends it to implement remote methods.



ORB Variable
private ORB orb;

Stores ORB reference.



setORB Method
public void setORB(ORB orb_val) {
    orb = orb_val;
}

Assigns ORB object to the server.

Add Method
public float add(float a, float b) {
    return a + b;
}

Performs addition and returns result.

Subtract Method
public float subtract(float a, float b) {
    return a - b;
}

Performs subtraction.

Multiply Method
public float multiply(float a, float b) {
    return a * b;
}

Performs multiplication.

Divide Method
public float divide(float a, float b) throws DivisionByZero {

Performs division.

If divisor is zero:

if (b == 0) throw new DivisionByZero();

It throws a custom exception.

Otherwise:

return a / b;

Returns division result.



Main Server Class
public class CalculatorServer {

Defines the server program.



Main Method
public static void main(String args[]) {

Execution starts here.




Initialize ORB
ORB orb = ORB.init(args, null);

Starts the CORBA ORB.

ORB manages communication between client and server.




Get RootPOA
POA rootpoa = POAHelper.narrow(
    orb.resolve_initial_references("RootPOA"));

Gets reference to RootPOA.



Activate POA Manager
rootpoa.the_POAManager().activate();

Activates POA manager so server can receive client requests.




Create Calculator Object
CalculatorImpl calculator = new CalculatorImpl();

Creates calculator servant object.





Set ORB
calculator.setORB(orb);

Passes ORB reference to servant.




Register Servant with ORB
org.omg.CORBA.Object ref =
rootpoa.servant_to_reference(calculator);

Converts servant object into CORBA object reference.





Narrow Object Reference
Calculator href = CalculatorHelper.narrow(ref);

Converts generic object reference into Calculator type.




Connect to Naming Service
org.omg.CORBA.Object objRef =
orb.resolve_initial_references("NameService");

Gets Naming Service reference.

Narrow Naming Service Object
NamingContextExt ncRef =
NamingContextExtHelper.narrow(objRef);

Converts generic object into Naming Service object.




Create Name Path
NameComponent path[] = ncRef.to_name("Calculator");

Creates name "Calculator" for the remote object.

Bind Object to Naming Service
ncRef.rebind(path, href);

Registers calculator object with the name "Calculator".

Now clients can find it.

Server Running Message
System.out.println("Calculator Server is running...");

Displays server status.

Wait for Client Requests
orb.run();

Keeps server running continuously.

Server waits for client method calls.

Exception Handling
catch (Exception e)

Handles server errors like:

ORB failure
Naming Service issue
Network problems



Overall Working
Server Starts
      ↓
ORB Initialized
      ↓
POA Activated
      ↓
Calculator Object Created
      ↓
Object Registered in Naming Service
      ↓
Server Waits for Client Requests

*/

/*
Basic Viva Questions



1. What is CORBA?

CORBA is a distributed technology used for communication between objects running on different machines and different programming
 languages.

2. What is the full form of ORB?

Object Request Broker

It acts as middleware between client and server.

3. What is the role of ORB?

ORB handles:

communication between client and server
sending requests
receiving responses
locating remote objects
4. What is IDL?

IDL stands for Interface Definition Language.

It defines methods that can be accessed remotely.

5. Why is IDL used?

IDL provides language independence.

A client in one language can communicate with a server written in another language.

6. What is a Stub?

Stub is the client-side proxy object.

It sends method requests to the server.

7. What is a Skeleton?

Skeleton is the server-side object that receives client requests and calls actual methods.

8. What is Naming Service?

Naming Service stores object references with names so clients can locate remote objects.

9. What is POA?

POA stands for Portable Object Adapter.

It manages CORBA server objects.

10. What is a Servant?

Servant is the actual server object implementing remote methods.

Example:

class CalculatorImpl extends CalculatorPOA
Questions Related to Your Code
11. Why do we use ORB.init()?
ORB orb = ORB.init(args, null);

It initializes the CORBA ORB.

12. Why do we use narrow()?

narrow() converts generic CORBA objects into specific object types.

13. Why is orb.run() used?

It keeps the server running and waiting for client requests.

14. What is rebind()?
ncRef.rebind(path, href);

It registers the object in Naming Service.

15. What happens when client calls a method?
Client calls stub method
ORB sends request
Server receives request
Method executes
Result returns to client
16. What is marshalling?

Converting data into transferable format for network communication.

17. What is unmarshalling?

Converting received data back into original format.

18. Why do we use exception handling in divide method?

To prevent division by zero errors.

19. What is DivisionByZero?

It is a user-defined CORBA exception.

20. Difference between local object and remote object?
Local Object	Remote Object
Exists in same system	Exists on another machine
Direct access	Access through network
*/