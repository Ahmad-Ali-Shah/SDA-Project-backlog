# Part 3: Code Integration — NetShield Employee Hierarchy

## 1. Project Directory Structure

```text
Deliverable4Java/
└── src/
    ├── Categories/
    │   ├── Faculty.java
    │   ├── ResearchAssistant.java
    │   └── Staff.java
    ├── employee/
    │   └── Employee.java
    └── Main.java
```

---

## 2. Java Source Code (Exact Formatting & Comments Preserved)

### `src/employee/Employee.java`
```java
package employee;



///////////////////////////////
///
/// Abstract class employee
///
/// //////////////////////////


public abstract class Employee {

    ///////////////////////////////
    ///
    /// Attributes
    ///
    /// //////////////////////////

    protected int empno;

    protected String name;

    protected String address;

    protected String city;

    protected int salary;

    protected String jobtitle;

    ////////////////////
    ///
    ///
    /// Display
    ///
    /// ///////////////////////////


    public void display(){
        System.out.println("Employee name: "+name);

        System.out.println("Job Title: "+jobtitle);

        System.out.println("Salary: "+salary);

    }

    ///////////////////////////////
    ///
    ///
    /// Constructor
    ///
    /// ////////////////////////////////

    public Employee(int e, String n, String a, String c, int s, String j){

        empno=e;

         name=n;

         address=a;

         city=c;

        salary=s;

         jobtitle=j;

    }

}
```

### `src/Categories/Faculty.java`
```java
package Categories;

import employee.Employee;

public class Faculty extends Employee{


    ///////////////////////////////
    ///
    /// Attributes
    ///
    /// ///////////////////////////////


    private int tax;

    private int medical_allowance;

    private int pension;

    private int research_allowance;



    //////////////////////////////////////
    ///
    /// Setters
    ///
    /// ////////////////////////////////////

    public void setMedicalAllowance(int m){

        if(m>115000)
            m=115000;

        this.medical_allowance=m;

    }


    //////////////////////////////////////
    ///
    /// Display
    ///
    /// ////////////////////////////////////

    @Override
    public void display(){

        System.out.println("Category: Faculty");

        super.display();

        System.out.println("Medical Allowance: "+medical_allowance);

        System.out.println("Gross Salary: "+calculateGrossSalary());

        System.out.println("Net Salary: "+ calculateNetSalary());

        System.out.println("Pension: "+pension);

    }



    //////////////////////////////////////
    ///
    /// Methods
    ///
    /// ////////////////////////////////////

    private int calculateGrossSalary(){

        return salary+research_allowance;

    }

    private int calculateNetSalary(){

        return calculateGrossSalary()-tax;

    }



    //////////////////////////////////////
    ///
    /// Constructor
    ///
    /// ////////////////////////////////////

    public Faculty(int e, String n, String a, String c, int s, String j, int t, int m, int p, int r){

        super(e,n,a,c,s,j);

        tax=t;

        setMedicalAllowance(m);

        pension=p;

        research_allowance=r;


    }
}
```

### `src/Categories/Staff.java`
```java
package Categories;

import employee.Employee;


///////////////////////////////
///
/// Staff class
///
/// //////////////////////////


public class Staff  extends Employee{

    //////////////////////////////
    ///
    /// Attributes
    ///
    /// //////////////////////////////

    private int tax;

    private int medical_allowance;

    private int pension;

    private int bonus;


    //////////////////////////////////
    ///
    /// Setters
    ///
    /// /////////////////////////////////

    public void setMedicalAllowance(int m){

        if(m>115000)
            m=115000;

        this.medical_allowance=m;

    }
    public void setBonus(int b){

        if(b>40000)
            b=40000;

        this.bonus=b;

    }


    //////////////////////////////////
    ///
    ///
    /// Display
    ///
    ///
    /// /////////////////////////////////

    @Override
    public void display(){

        System.out.println("Category: Staff");

        super.display();

        System.out.println("Medical Allowance: "+medical_allowance);

        System.out.println("Gross Salary: "+calculateGrossSalary());

        System.out.println("Net Salary: "+ calculateNetSalary());

        System.out.println("Pension: "+pension);

    }

    ////////////////////////////////////
    ///
    /// Methods for calculating gross salar and net
    ///
    /// ////////////////////////////////////

    private int calculateGrossSalary(){

        return salary+bonus;

    }

    private int calculateNetSalary(){

        return calculateGrossSalary()-tax;

    }

    /////////////////////////////////
    ///
    /// Constructor
    ///
    /// ///////////////////////////////

    public Staff(int e, String n, String a, String c, int s, String j, int t, int m, int p, int b){

        super(e,n,a,c,s,j);

        tax=t;

        setMedicalAllowance(m);

        pension=p;

        setBonus(b);


    }


}
```

### `src/Categories/ResearchAssistant.java`
```java
package Categories;

import employee.Employee;




public class ResearchAssistant extends Employee {

    ///////////////////////////////
    ///
    /// Attributes
    ///
    /// ///////////////////////////////

    private int research_fund;

    private int overtime;


    ///////////////////////////////
    ///
    /// Display
    ///
    /// ///////////////////////////////

    @Override
    public void display(){

        System.out.println("Category: Research Assistant");

        super.display();

        System.out.println("Gross Salary: "+calculateGrossSalary());

        System.out.println("Net Salary: "+ calculateNetSalary());

    }


    //////////////////////////////////////
    ///
    /// Methods
    ///
    /// ////////////////////////////////////


    private int calculateGrossSalary(){

        return salary+overtime*2000;

    }

    private int calculateNetSalary(){

        return calculateGrossSalary();

    }
    //////////////////////////////////////
    ///
    /// constructor
    ///
    /// ////////////////////////////////////

    public ResearchAssistant(int e, String n, String a, String c, int s, String j, int r, int o){

        super(e,n,a,c,s,j);

        research_fund=r;

        overtime=o;

    }

}

```

### `src/Main.java`
```java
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
```

---

## 3. Console Output
```text
Category: Faculty
Employee name: Ahmed
Job Title: Professor
Salary: 100000
Medical Allowance: 30000
Gross Salary: 120000
Net Salary: 110000
Pension: 50000

------------------------------------
Category: Faculty
Employee name: Sara
Job Title: Associate Professor
Salary: 90000
Medical Allowance: 25000
Gross Salary: 105000
Net Salary: 97000
Pension: 40000

------------------------------------
Category: Faculty
Employee name: Bilal
Job Title: Assistant Professor
Salary: 75000
Medical Allowance: 20000
Gross Salary: 85000
Net Salary: 79000
Pension: 30000

------------------------------------
Category: Faculty
Employee name: Fatima
Job Title: Lecturer
Salary: 60000
Medical Allowance: 15000
Gross Salary: 68000
Net Salary: 64000
Pension: 20000

------------------------------------
Category: Staff
Employee name: Ali
Job Title: Sweeper
Salary: 50000
Medical Allowance: 15000
Gross Salary: 55000
Net Salary: 50000
Pension: 25000

------------------------------------
Category: Staff
Employee name: Usman
Job Title: Clerk
Salary: 55000
Medical Allowance: 16000
Gross Salary: 61000
Net Salary: 55000
Pension: 26000

------------------------------------
Category: Research Assistant
Employee name: Hamza
Job Title: Researcher
Salary: 80000
Gross Salary: 84000
Net Salary: 84000

------------------------------------
Category: Research Assistant
Employee name: Zainab
Job Title: Researcher
Salary: 70000
Gross Salary: 72000
Net Salary: 72000

------------------------------------
Category: Research Assistant
Employee name: Hassan
Job Title: Researcher
Salary: 85000
Gross Salary: 91000
Net Salary: 91000

------------------------------------
```

---

## 4. Describe How You Manage Override and Polymorphism in Your Java Program

### 1. How We Manage Method Overriding (`display()`, `@Override`, and `super.display()`)
- **Base Method in Parent Class (`Employee.java`):** The abstract parent class `Employee` defines `public void display()`, which prints the common fields shared by every employee: `name`, `jobtitle`, and `salary`.
- **Overriding in Child Classes (`Faculty`, `Staff`, `ResearchAssistant`):** Each child class extends `Employee` and defines its own `public void display()` method with the exact same method name, return type (`void`), and parameter list.
- **Using the `@Override` Annotation (Works With or Without It):** We placed `@Override` above `public void display()` in `Faculty`, `Staff`, and `ResearchAssistant`. In Java, **without `@Override` there is no issue, and with `@Override` there is no issue** — runtime overriding happens automatically whenever the method signature matches the parent class, while placing `@Override` adds a clean compile-time check.
- **Reusing Parent Code via `super.display()`:** Inside each child class's overridden `display()` method, we first print the category name (`Category: Faculty`, `Category: Staff`, or `Category: Research Assistant`), then call `super.display()` to run the parent `Employee.display()` logic without repeating code, and finally print the category-specific values (`medical_allowance`, `calculateGrossSalary()`, `calculateNetSalary()`, and `pension` for `Faculty` and `Staff`; and `calculateGrossSalary()` and `calculateNetSalary()` for `ResearchAssistant`).

### 2. How We Manage Polymorphism (`abstract class Employee` & `ArrayList<Employee>`)
- **Abstract Parent Reference & Upcasting:** `Employee` is declared as `public abstract class Employee` so it acts as a general parent type. In `Main.java`, we create one polymorphic list `ArrayList<Employee> employees = new ArrayList<>();` and store all 9 objects (**4 `Faculty`, 2 `Staff`, and 3 `ResearchAssistant`**) inside that single `Employee` collection.
- **Dynamic Method Dispatch at Runtime:** In the loop `for(Employee e : employees) { e.display(); }`, even though the variable `e` is of type `Employee`, Java checks the actual object type stored in memory at runtime (`Faculty`, `Staff`, or `ResearchAssistant`) and automatically calls that specific class's overridden `display()` method.
