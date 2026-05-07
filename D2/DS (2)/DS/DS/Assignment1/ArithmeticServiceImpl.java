// Source code is decompiled from a .class file using FernFlower decompiler (from Intellij IDEA).
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

public class ArithmeticServiceImpl extends UnicastRemoteObject implements ArithmeticService {
   public ArithmeticServiceImpl() throws RemoteException {
   }

   public double add(double var1, double var3) throws RemoteException {
      return var1 + var3;
   }

   public double subtract(double var1, double var3) throws RemoteException {
      return var1 - var3;
   }

   public double multiply(double var1, double var3) throws RemoteException {
      return var1 * var3;
   }

   public double divide(double var1, double var3) throws RemoteException {
      if (var3 == 0.0) {
         throw new RemoteException("Cannot divide by zero");
      } else {
         return var1 / var3;
      }
   }
}



/*
🔹 Simple Explanation of the Code
✔ 1. Import Statements
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

RemoteException → handles network errors

UnicastRemoteObject → makes the object remotely accessible

✔ 2. Class Declaration
public class ArithmeticServiceImpl extends UnicastRemoteObject implements ArithmeticService
This class:
Implements ArithmeticService (interface)
Extends UnicastRemoteObject (enables RMI communication)

👉 Meaning: This class becomes a remote object that client can access over network

✔ 3. Constructor
public ArithmeticServiceImpl() throws RemoteException {
}
Required for RMI
Initializes the remote object
Must throw RemoteException


🔹 Main Logic
if (var3 == 0.0)
Checks if the second number is zero
Division by zero is not allowed in mathematics

❌ If denominator is zero
throw new RemoteException("Cannot divide by zero");
Throws an error to the client
Message: Cannot divide by zero
Prevents system crash or invalid result

✔ If denominator is valid
return var1 / var3;
Performs normal division
Returns result to the client

*/