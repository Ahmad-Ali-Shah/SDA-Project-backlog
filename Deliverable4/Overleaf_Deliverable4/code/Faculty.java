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
