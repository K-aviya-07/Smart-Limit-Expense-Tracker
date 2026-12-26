<div align="center">

<img src="docs/images/app-icon.svg" width="104" alt="Smart Limit app icon" />

# Smart Limit Expense Tracker

### Your budget. Your boundaries. Your financial clarity.

Track monthly spending, stay aware of your remaining budget, and keep expense records organized with a Java Swing desktop application.

![Java](https://img.shields.io/badge/Java-Swing-orange?logo=openjdk&logoColor=white)
![Desktop](https://img.shields.io/badge/App-Desktop-0f766e)
![Storage](https://img.shields.io/badge/Storage-File%20handling-2563eb)
![Status](https://img.shields.io/badge/Project-Java%20application-16a34a)

</div>

![Smart Limit feature showcase — designed illustration, not a live application screenshot](docs/images/readme-showcase.svg)

<p align="center"><sub>Product illustration based on the features implemented in this repository.</sub></p>

---

## ✨ What you can do

| Feature | How it helps |
| --- | --- |
| **Monthly spending limit** | Set a budget for the month and monitor the amount available. |
| **Minimum balance threshold** | Set a balance level and receive an in-app warning when it is reached. |
| **Expense recording** | Add an expense with its ID, category, amount, description and date. |
| **Expense lookup** | Search for a saved expense using its ID. |
| **Expense deletion** | Remove an expense record when needed. |
| **Spending summary** | View total spent, remaining amount and highest expense. |
| **Monthly reports & archives** | Generate a report and open the local archives folder. |

## 🧭 How it works

1. Launch the desktop application.
2. Set your monthly limit and minimum balance.
3. Add expenses using a category, amount and description.
4. Review your spending summary as you manage expenses.
5. Search or delete records by expense ID.
6. Generate a monthly report and revisit saved archives.

## 🖥️ Interface at a glance

- **Budget controls** — monthly limit and minimum-balance settings.
- **Expense form** — ID, category, amount and description.
- **Summary labels** — total spent, remaining amount and highest expense.
- **Archive actions** — generate a report or open the archives directory.

## 🧰 Built with

- **Java** — application logic
- **Java Swing** — desktop interface
- **ArrayList** — in-memory expense collection
- **Java file I/O and object streams** — local persistence
- **NetBeans / Ant project files** — project build setup

## 🚀 Run locally

**Requirements:** a compatible JDK and Apache NetBeans (recommended for this project).

1. Clone the repository:

   ```bash
   git clone https://github.com/K-aviya-07/Smart-Limit-Expense-Tracker.git
   ```

2. Open the project folder in NetBeans.
3. Build the project using its Ant project configuration.
4. Run the `expensetracker.LimitFrame` class (the application entry point).

> The application stores its data in local files such as `expenses.dat`, `budget.dat` and `carryforward.dat`. Keep these files in the expected working directory so saved data can be loaded again.

## 📁 Project structure

```text
.
├── src/expensetracker/
│   ├── Expense.java
│   ├── ExpenseManager.java
│   ├── LimitFrame.java
│   └── ReportGenerator.java
├── docs/images/
│   ├── app-icon.svg
│   └── readme-showcase.svg
├── build.xml
└── README.md
```

## 👩‍💻 Author

**Kaviya Dharshini C**

<div align="center">

Made with ☕ and Java

</div>
