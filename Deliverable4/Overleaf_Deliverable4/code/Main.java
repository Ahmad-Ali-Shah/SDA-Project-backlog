import employee.Employee;
import Categories.Faculty;
import Categories.Staff;
import Categories.ResearchAssistant;

import java.util.ArrayList;

public class Main {

    public static void main(String[] args) {

        // ARRAY LIST FOR STORING DATA

        ArrayList<Employee> employees= new ArrayList<>();

        // FACULITY

        employees.add(new Faculty(1, "Ahmed", "Street 10", "Islamabad", 100000, "Professor", 10000, 30000, 50000, 20000));

        employees.add(new Faculty(2, "Sara", "Street 21", "Karachi", 90000, "Associate Professor", 8000, 25000, 40000, 15000));

        employees.add(new Faculty(3, "Bilal", "Street 33", "Lahore", 75000, "Assistant Professor", 6000, 20000, 30000, 10000));

        employees.add(new Faculty(4, "Fatima", "Street 14", "Multan", 60000, "Lecturer", 4000, 15000, 20000, 8000));


        // STAFF

        employees.add(new Staff(5, "Ali", "Street 11", "Lahore", 50000, "Sweeper", 5000, 15000, 25000, 5000));
        employees.add(new Staff(6, "Usman", "Street 45", "Rawalpindi", 55000, "Clerk", 6000, 16000, 26000, 6000));

        // REAEARCH ASSISTENT

        employees.add(new ResearchAssistant(7, "Hamza", "Street 12", "Peshawar", 80000, "Researcher", 30000, 2));
        employees.add(new ResearchAssistant(8, "Zainab", "Street 60", "Quetta", 70000, "Researcher", 25000, 1));
        employees.add(new ResearchAssistant(9, "Hassan", "Street 72", "Faisalabad", 85000, "Researcher", 32000, 3));

        for(Employee e: employees){
            e.display();
            System.out.println();


            //////////////////////
            //Accoding to the input
            ///////////////////////

            System.out.println("------------------------------------");

        }
    }
}
