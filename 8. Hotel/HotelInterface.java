// Import Remote interface
// Required for creating remote methods
import java.rmi.Remote;


// Import RemoteException
// Handles network related exceptions
import java.rmi.RemoteException;



// Create remote interface
// All remote methods must be declared here
public interface HotelInterface extends Remote {



    // Remote method to book room
    // Takes guest name as input
    // Returns booking message
    // throws RemoteException handles communication errors
    String bookRoom(String guestName)
            throws RemoteException;



    // Remote method to cancel booking
    // Takes guest name as input
    // Returns cancellation message
    String cancelBooking(String guestName)
            throws RemoteException;
}