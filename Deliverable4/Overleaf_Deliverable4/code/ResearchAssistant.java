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

