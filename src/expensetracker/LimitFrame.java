package expensetracker;

import javax.swing.*;
import java.awt.*;
import java.io.File;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.awt.Desktop;

public class LimitFrame extends JFrame {

    private JTextField txtLimit;
    private JTextField txtMinBalance;

    private JTextField txtExpenseId;
    private JComboBox<String> cmbCategory;
    private JTextField txtAmount;
    private JTextField txtDescription;

    private JButton btnSetLimit;
    private JButton btnAddExpense;
    private JButton btnSearchExpense;
    private JButton btnDeleteExpense;
    private JButton btnGenerateArchive;
    private JButton btnOpenArchives;
    private JButton btnClear;

    private JLabel lblTotalSpent;
    private JLabel lblRemaining;
    private JLabel lblHighest;
    private JLabel lblDate;

    private ExpenseManager manager =new ExpenseManager();

    public LimitFrame() {
        manager.loadExpenses();
        manager.loadLimit();
        
        setTitle("Smart Limit Expense Tracker");
        setSize(700,600);
        setLocationRelativeTo(null);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLayout(new GridLayout(0,2,10,10));
        
        txtLimit = new JTextField();
        txtMinBalance = new JTextField();
        
        txtExpenseId = new JTextField();
        String categories[] = {"Food","Travel","Shopping","Education","Medical","Entertainment","Bills","Fuel","Recharge","Others"};

        cmbCategory =new JComboBox<>(categories);
        txtAmount = new JTextField();
        txtDescription = new JTextField();
        txtLimit.setText(String.valueOf(manager.getLimit()));
        txtMinBalance.setText(String.valueOf(manager.getMinimumBalance()));

        btnSetLimit =new JButton("Set Limit");
        btnAddExpense =new JButton("Add Expense");
        btnSearchExpense =new JButton("Search Expense");
        btnDeleteExpense =new JButton("Delete Expense");
        btnGenerateArchive =new JButton("Generate Archive");
        btnOpenArchives =new JButton("Open Archives");
        btnClear =new JButton("Clear");

        lblDate = new JLabel("Date : "+ LocalDate.now().format(DateTimeFormatter.ofPattern("dd-MM-yyyy")));
        lblTotalSpent =new JLabel("Total Spent : ₹0");
        lblRemaining =new JLabel("Remaining : ₹0");
        lblHighest =new JLabel("Highest Expense : ₹0");

        add(new JLabel("Today's Date"));
        add(lblDate);
        add(new JLabel("Limit Amount"));
        add(txtLimit);
        add(new JLabel("Minimum Balance"));
        add(txtMinBalance);
        add(btnSetLimit);
        add(new JLabel(""));
        add(new JLabel("Expense ID"));
        add(txtExpenseId);
        add(new JLabel("Category"));
        add(cmbCategory);
        add(new JLabel("Amount"));
        add(txtAmount);
        add(new JLabel("Description"));
        add(txtDescription);
        add(btnAddExpense);
        add(btnSearchExpense);
        add(btnDeleteExpense);
        add(btnClear);
        add(lblTotalSpent);
        add(lblRemaining);
        add(lblHighest);
        add(new JLabel(""));
        add(btnGenerateArchive);
        add(btnOpenArchives);
        
        btnSetLimit.addActionListener(e -> saveLimit());
        btnAddExpense.addActionListener(e -> addExpense());
        btnSearchExpense.addActionListener(e -> searchExpense());
        btnDeleteExpense.addActionListener(e -> deleteExpense());
        btnGenerateArchive.addActionListener(e -> generateArchive());
        btnOpenArchives.addActionListener(e -> openArchives());
        btnClear.addActionListener(e -> clearFields());

        setVisible(true);
    }

    private void saveLimit() {

        try {
            double budget =Double.parseDouble(txtLimit.getText());
            double minBalance =Double.parseDouble(txtMinBalance.getText());
            manager.setLimit(budget,minBalance);
            manager.saveLimit();
            updateSummary();
            JOptionPane.showMessageDialog(this,"Limit Set");
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,"Enter valid limit details");
        }
    }

    private void addExpense() {

        try {
            if(txtExpenseId.getText().trim().isEmpty()
            ||cmbCategory.getSelectedItem().toString().trim().isEmpty()
            || txtAmount.getText().trim().isEmpty()
            || txtDescription.getText().trim().isEmpty()) {

                JOptionPane.showMessageDialog(this,"All fields are required");
                return;
            }
            int id =Integer.parseInt(txtExpenseId.getText());
            String category =cmbCategory.getSelectedItem().toString();
            double amount =Double.parseDouble(txtAmount.getText());
            String description =txtDescription.getText();
            if(amount <= 0) {
                JOptionPane.showMessageDialog(this,"Amount must be greater than zero");
                return;
            }
            if(amount >manager.getRemainingAmount()&& manager.getLimit() > 0) {
                JOptionPane.showMessageDialog(this,"Limit exceeded");
                return;
            }
            String expenseDate =LocalDate.now().format(DateTimeFormatter.ofPattern("dd-MM-yyyy"));
            Expense expense =new Expense(id,category,amount,description,expenseDate);
            manager.addExpense(expense);
            manager.saveExpenses();
            updateSummary();
            JOptionPane.showMessageDialog(this,"Expense Added Successfully");
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,"Invalid Input");
        }
        clearFields();
    }

    private void searchExpense() {

        try {
            int id = Integer.parseInt(txtExpenseId.getText());
            for(Expense e : manager.getExpenses()) {
                if(e.getExpenseId() == id) {
                    cmbCategory.setSelectedItem(e.getCategory());
                    txtAmount.setText(String.valueOf(e.getAmount()));
                    txtDescription.setText(e.getDescription());
                    JOptionPane.showMessageDialog(this,"Expense Found\n\n"+"Date : "+e.getDate());
                    return;
                }
            }
            JOptionPane.showMessageDialog(this,"Expense Not Found");
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,"Invalid ID");
        }
    }

    private void deleteExpense() {

        try {
            int id = Integer.parseInt(txtExpenseId.getText());
            boolean deleted =manager.deleteExpense(id);
            if(deleted) {
                updateSummary();
                JOptionPane.showMessageDialog(this,"Expense Deleted");
                clearFields();
            } else {
                JOptionPane.showMessageDialog(this,"Expense Not Found");
            }
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,"Invalid ID");
        }
    }

    private void generateArchive() {

        try {
            ReportGenerator.generateReport(manager);
            JOptionPane.showMessageDialog(this,"Monthly report generated");
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,e.getMessage());
        }
    }

    private void openArchives() {

        try {
            File folder =new File("archives");
            if(!folder.exists()) {
                folder.mkdir();
            }
            Desktop.getDesktop().open(folder);
        } catch(Exception e) {
            JOptionPane.showMessageDialog(this,e.getMessage());
        }
    }

    private void clearFields() {

        txtExpenseId.setText("");
        cmbCategory.setSelectedIndex(0);
        txtAmount.setText("");
        txtDescription.setText("");

        txtExpenseId.requestFocus();
    }

    private void updateSummary() {

        lblTotalSpent.setText("Total Spent : ₹"+ manager.getTotalSpent());
        lblRemaining.setText("Remaining : ₹"+ manager.getRemainingAmount());
        lblHighest.setText("Highest Expense : ₹"+ manager.getHighestExpense());

        if(manager.getRemainingAmount()< manager.getMinimumBalance()) {
            JOptionPane.showMessageDialog(this,"Warning: Minimum balance reached");
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(
                LimitFrame::new);
    }
}