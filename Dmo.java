import java.util.*;
import java.util.stream.Collectors;

class DemoProgram {
    private String name;
    private String department;
    private double salary;

    public DemoProgram(String name, String department, double salary) {
        this.name = name;
        this.department = department;
        this.salary = salary;
    }

    public String getName() {
        return name;
    }

    public double getSalary() {
        return salary;
    }
}

public class Dmo {
    public static void main(String[] args) {

        List<DemoProgram> employees = Arrays.asList(
                new DemoProgram("Aarav", "IT", 8000),
                new DemoProgram("Priya", "HR", 6000),
                new DemoProgram("Rohan", "IT", 9500),
                new DemoProgram("Sneha", "Finance", 7200)
        );

        List<String> highEarners = employees.stream()
                .filter(emp -> emp.getSalary() > 70000)
                .map(DemoProgram::getName)
                .sorted()
                .collect(Collectors.toList());

        System.out.println(highEarners);
    }
}