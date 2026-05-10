import java.rmi.*;

public interface Add extends Remote
{
    String concat(String a, String b) throws RemoteException;
}