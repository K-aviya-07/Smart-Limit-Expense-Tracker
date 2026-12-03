package expensetracker;
import java.io.File;
import java.io.FileWriter;
import java.time.LocalDate;
import java.time.Month;

public class ReportGenerator {
    public static void generateReport(ExpenseManager manager) throws Exception {
        File folder = new File("archives");
        if(!folder.exists()) {
            folder.mkdir();
        }
        Month month = LocalDate.now().getMonth();
        int year = LocalDate.now().getYear();
        FileWriter writer = new FileWriter("archives/"+ month+ "_"+ year+ ".txt");
        writer.write("MONTHLY EXPENSE REPORT\n\n");
        writer.write("Limit : "+ manager.getLimit()+ "\n");
        writer.write("Spent : "+ manager.getTotalSpent()+ "\n");
        writer.write("Remaining : "+ manager.getRemainingAmount()+ "\n\n");
        writer.write("Expenses\n");
        for(Expense e :manager.getExpenses()) {
           writer.write("ID : "+ e.getExpenseId()+ "\nCategory : "+ e.getCategory()+ "\nAmount : ₹"+ e.getAmount()+ "\nDescription : "+ e.getDescription()+ "\nDate : "+ e.getDate()+ "\n\n");
        }
        writer.close();
    }
}