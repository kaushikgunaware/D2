import java.rmi.Remote;
import java.rmi.RemoteException;

public interface ArithmeticService extends Remote {
    double add(double a, double b) throws RemoteException;
    double subtract(double a, double b) throws RemoteException;
    double multiply(double a, double b) throws RemoteException;
    double divide(double a, double b) throws RemoteException;
}














/*
This is a Java RMI Remote Interface. It defines the methods that a client can call remotely on the server.

🔹 Simple Explanation of the Code
import java.rmi.Remote;
import java.rmi.RemoteException;
These are RMI libraries.
Remote is used to mark an interface as a remote service.

RemoteException handles network-related errors.
public interface ArithmeticService extends Remote

This is a remote interface.
It extends Remote, which means its methods can be called from another machine (client).


🔹 Methods in the Interface

double add(double a, double b) throws RemoteException;
Adds two numbers remotely.

double subtract(double a, double b) throws RemoteException;
Subtracts two numbers.

double multiply(double a, double b) throws RemoteException;
Multiplies two numbers.

double divide(double a, double b) throws RemoteException;
Divides two numbers.


🔹 Why throws RemoteException?
Because network communication can fail.
Example: server down, connection lost, etc.

🔹 Overall Purpose

This interface acts like a contract between client and server:

Server must implement these methods
Client can call them remotely using RMI
*/