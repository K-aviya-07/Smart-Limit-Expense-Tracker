package expensetracker;
import java.io.Serializable;
public class Expense implements Serializable {
    private int expenseId;
    private String category;
    private double amount;
    private String description;
    private String date;

    public Expense(int expenseId,String category,double amount,String description,String date) {
        this.expenseId = expenseId;
        this.category = category;
        this.amount = amount;
        this.description = description;
        this.date = date;
    }

    public int getExpenseId() {
        return expenseId;
    }

    public String getCategory() {
        return category;
    }

    public double getAmount() {
        return amount;
    }

    public String getDescription() {
        return description;
    }

    public String getDate() {
        return date;
    }
}