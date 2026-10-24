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
