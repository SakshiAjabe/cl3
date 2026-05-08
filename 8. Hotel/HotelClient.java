// Import registry classes
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;


// Import Scanner class
// Used to take user input
import java.util.Scanner;



// Create client class
public class HotelClient {



    // Main method
    public static void main(String[] args) {

        try {



            // Connect to RMI registry
            Registry registry =
                    LocateRegistry.getRegistry(
                            "localhost",
                            1099
                    );



            // Lookup remote object
            // HotelService is registered name
            HotelInterface hotel =
                    (HotelInterface)
                            registry.lookup(
                                    "HotelService"
                            );



            // Create Scanner object
            Scanner sc = new Scanner(System.in);



            // Display menu
            System.out.println("1. Book Room");
            System.out.println("2. Cancel Booking");



            // Take user choice
            System.out.print("Enter choice: ");

            int choice = sc.nextInt();



            // Clear input buffer
            sc.nextLine();



            // Book room operation
            if (choice == 1) {



                // Take guest name
                System.out.print(
                        "Enter guest name: "
                );

                String guestName =
                        sc.nextLine();



                // Call remote method
                String result =
                        hotel.bookRoom(
                                guestName
                        );



                // Display result
                System.out.println(result);
            }



            // Cancel booking operation
            else if (choice == 2) {



                // Take guest name
                System.out.print(
                        "Enter guest name: "
                );

                String guestName =
                        sc.nextLine();



                // Call remote method
                String result =
                        hotel.cancelBooking(
                                guestName
                        );



                // Display result
                System.out.println(result);
            }



            // Invalid menu choice
            else {

                System.out.println(
                        "Invalid Choice"
                );
            }

        } catch (Exception e) {



            // Display exception
            System.out.println(e);
        }
    }
}














// How to Run the Program
// Step 1: Install Java

// Install:

// Java JDK Download

// Check installation:

// java -version
// Step 2: Create Files

// Create these files:

// HotelInterface.java
// HotelImplementation.java
// HotelServer.java
// HotelClient.java

// Paste corresponding code into each file.

// Step 3: Open Terminal

// Open terminal in project folder.

// Step 4: Compile Java Files

// Run:

// javac *.java

// This creates .class files.

// Step 5: Run Server

// Run:

// java HotelServer

// Output:

// Hotel Server is Running...

// Keep server terminal running.

// Step 6: Run Client

// Open another terminal.

// Run:

// java HotelClient
// Step 7: Perform Operations
// Book Room
// 1. Book Room
// 2. Cancel Booking
// Enter choice: 1
// Enter guest name: Sakshi

// Output:

// Room booked successfully for Sakshi Room Number: 1
// Cancel Booking
// 1. Book Room
// 2. Cancel Booking
// Enter choice: 2
// Enter guest name: Sakshi

// Output:

// Booking cancelled for Sakshi
// Working of Program
// Server starts and creates remote object.
// Server registers object in RMI registry.
// Client connects to registry.
// Client invokes remote methods.
// Server processes request.
// Result is returned to client.
// Concepts Used
// Remote Method Invocation
// Distributed Computing
// Client-Server Architecture