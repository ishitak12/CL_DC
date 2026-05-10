import java.rmi.*;

public class AddClient
{
    public static void main(String args[]) throws Exception
    {
        Add obj = (Add) Naming.lookup("rmi://localhost/ABC");

        System.out.println(obj.concat("Hello ", "World"));
    }
}