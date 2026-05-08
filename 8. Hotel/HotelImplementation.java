// Import UnicastRemoteObject
// Makes object remotely accessible
import java.rmi.server.UnicastRemoteObject;


// Import RemoteException
import java.rmi.RemoteException;


// Import HashMap
// Used to store booking information
import java.util.HashMap;



// Create implementation class
// Implements remote interface
public class HotelImplementation
        extends UnicastRemoteObject
        implements HotelInterface {



    // HashMap stores:
    // Guest Name -> Room Number
    HashMap<String, Integer> bookings;



    // Variable to generate room numbers
    int roomNumber = 1;



    // Constructor
    protected HotelImplementation()
            throws RemoteException {

        // Call parent constructor
        super();

        // Initialize HashMap
        bookings = new HashMap<>();
    }



    // Method to book room
    @Override
    public String bookRoom(String guestName)
            throws RemoteException {



        // Check whether guest already booked room
        if (bookings.containsKey(guestName)) {

            // Return message if booking already exists
            return "Room already booked for "
                    + guestName;
        }



        // Store booking in HashMap
        bookings.put(guestName, roomNumber);



        // Create success message
        String result =
                "Room booked successfully for "
                        + guestName
                        + " Room Number: "
                        + roomNumber;



        // Increase room number for next booking
        roomNumber++;



        // Return booking result
        return result;
    }



    // Method to cancel booking
    @Override
    public String cancelBooking(String guestName)
            throws RemoteException {



        // Check if booking exists
        if (bookings.containsKey(guestName)) {



            // Remove booking
            bookings.remove(guestName);



            // Return cancellation message
            return "Booking cancelled for "
                    + guestName;
        }



        // Return message if booking not found
        return "No booking found for "
                + guestName;
    }
}