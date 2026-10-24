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
