// Import registry classes
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;



// Create server class
public class HotelServer {



    // Main method
    public static void main(String[] args) {

        try {



            // Create object of implementation class
            HotelImplementation hotel =
                    new HotelImplementation();



            // Create RMI registry on port 1099
            // Registry stores remote objects
            Registry registry =
                    LocateRegistry.createRegistry(1099);



            // Bind object with service name
            // Client uses this name to access object
            registry.rebind(
                    "HotelService",
                    hotel
            );



            // Display server running message
            System.out.println(
                    "Hotel Server is Running..."
            );

        } catch (Exception e) {



            // Display exception
            System.out.println(e);
        }
    }
}