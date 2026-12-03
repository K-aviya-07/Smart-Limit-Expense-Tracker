package expensetracker;
import java.util.ArrayList;
import java.io.*;
import java.util.ArrayList;

public class ExpenseManager {
    private ArrayList<Expense> expenses =
            new ArrayList<>();
    private double monthlyLimit;
    private double minimumBalance;
    public void setLimit(double limit,double minBalance) {
        this.monthlyLimit = limit;
        this.minimumBalance = minBalance;
    }

    public double getLimit() {
        return monthlyLimit;
    }

    public double getMinimumBalance() {
        return minimumBalance;
    }

    public void addExpense(Expense e) {
        expenses.add(e);
    }

    public ArrayList<Expense> getExpenses() {
        return expenses;
    }

    public double getTotalSpent() {
        double total = 0;
        for(Expense e : expenses) {
            total += e.getAmount();
        }
        return total;
    }
    
    public void saveExpenses() {

    try {
        ObjectOutputStream out =new ObjectOutputStream(new FileOutputStream("expenses.dat"));
        out.writeObject(expenses);
        out.close();
    } catch(Exception e) {
        e.printStackTrace();
    }
}

    @SuppressWarnings("unchecked")

public void loadExpenses() {

    try {
        File file =new File("expenses.dat");
        if(!file.exists()) {
            return;
        }
        ObjectInputStream in =new ObjectInputStream(new FileInputStream(file));
        expenses =(ArrayList<Expense>)in.readObject();
        in.close();
    } catch(Exception e) {
        e.printStackTrace();
    }
}

    public void saveLimit() {

    try {
        PrintWriter writer =new PrintWriter("budget.dat");
        writer.println(monthlyLimit);
        writer.println(minimumBalance);
        writer.close();
    } catch(Exception e) {
        e.printStackTrace();
    }
}
    
    public void loadLimit() {

    try {
        File file =new File("limit.dat");
        if(!file.exists())
            return;
        BufferedReader reader =new BufferedReader(new FileReader(file));
        monthlyLimit =Double.parseDouble(reader.readLine());
        minimumBalance =Double.parseDouble(reader.readLine());
        reader.close();
        monthlyLimit += loadCarryForward();
    } catch(Exception e) {
        e.printStackTrace();
    }
}
    public double getRemainingAmount() {
        return monthlyLimit - getTotalSpent();
    }

    public double getHighestExpense() {
        double highest = 0;
        for(Expense e : expenses) {
            if(e.getAmount() > highest) {
                highest = e.getAmount();
            }
        }
        return highest;
    }

    public boolean deleteExpense(int id) {
        for(Expense e : expenses) {
            if(e.getExpenseId() == id) {
                expenses.remove(e);
                return true;
            }
        }
        return false;
    }
    public void saveCarryForward() {

    try {
        double remaining =getRemainingAmount();
        PrintWriter writer =new PrintWriter("carryforward.dat");
        writer.println(remaining);
        writer.close();
    }
    catch(Exception e) {
        e.printStackTrace();
    }
}
    
    public double loadCarryForward() {

    try {
        File file =new File("carryforward.dat");
        if(!file.exists()) {
            return 0;
        }
        BufferedReader reader =new BufferedReader(new FileReader(file));
        double carry =Double.parseDouble(reader.readLine());
        reader.close();
        return carry;
    }
    catch(Exception e) {
        e.printStackTrace();
    }
    return 0;
}
}