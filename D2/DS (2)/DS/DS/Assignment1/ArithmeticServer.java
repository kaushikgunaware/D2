import java.rmi.Naming;
import java.rmi.registry.LocateRegistry;

public class ArithmeticServer {
    public static void main(String[] args) {
        try {
            // Start RMI registry on default port 1099
            LocateRegistry.createRegistry(1099);

            ArithmeticServiceImpl arithmeticService = new ArithmeticServiceImpl();

            // Bind service
            Naming.rebind("rmi://localhost/ArithmeticService", arithmeticService);

            System.out.println("Arithmetic Server is ready...");
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}

/*
This is a simple RMI (Remote Method Invocation) Server program in Java. It is used to create and register a remote service so that
a client program can call methods from another machine (or same system) as if they are local.

🔹 Simple Explanation of the Code

import java.rmi.Naming;
import java.rmi.registry.LocateRegistry;
These are RMI libraries.
Naming is used to register and look up remote objects.
LocateRegistry is used to start the RMI registry.


LocateRegistry.createRegistry(1099);
Starts the RMI Registry on port 1099 (default port).
Registry is like a “phone book” that stores service names and objects.


ArithmeticServiceImpl arithmeticService = new ArithmeticServiceImpl();
Creates an object of the service implementation class.
This class contains actual logic (like add, subtract, etc.).


Naming.rebind("rmi://localhost/ArithmeticService", arithmeticService);
Registers (binds) the service with name ArithmeticService.


localhost means the service is running on the same machine.
Clients can now access this service using this name.


System.out.println("Arithmetic Server is ready...");
Displays message that server is running successfully.


🔹 Overall Working
RMI Registry starts on port 1099
Service object is created
Service is registered in registry with name ArithmeticService
Client can now connect and call methods remotely


🔹 What is RMI?

Java Remote Method Invocation (RMI) is a Java mechanism that allows an object running in one Java Virtual Machine (JVM) to invoke
methods of an object running in another JVM.
*/