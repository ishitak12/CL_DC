import java.rmi.*;
import java.rmi.server.*;
import java.rmi.registry.*;

public class AddServer extends UnicastRemoteObject implements Add
{
    AddServer() throws RemoteException {}

    public String concat(String a, String b)
    {
        return a + b;
    }

    public static void main(String args[]) throws Exception
    {
        LocateRegistry.createRegistry(1099);

        AddServer obj = new AddServer();

        Naming.rebind("ABC", obj);

        System.out.println("Server Ready");
    }
}