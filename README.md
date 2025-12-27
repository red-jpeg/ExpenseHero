# ExpenseHero

**ExpenseHero** is a simple yet powerful personal expense tracking web application built with **Flask** and **SQLite**.

> Made by **Ahmet**
> EdX: *Ahmet_Cagan*
> GitHub: *red-jpeg*

ExpenseHero helps users take control of their finances by tracking daily expenses, organizing spending by category, setting budgets, and visualizing financial habits through a clean and responsive interface.

🎥 **Project Demo Video:**
[https://www.youtube.com/watch?v=PdJC5pSmZcM]

---

## ✨ Features

* **Expense Management**
  Add, view, edit, and delete daily expenses with descriptions, categories, and amounts.

* **Category Tracking with Colors**
  Expenses are grouped into categories such as Food, Transport, Entertainment, and more, each with distinct color-coding for better visual clarity.

* **Monthly Budgeting**
  Set spending limits per category and receive visual warnings when you approach or exceed your budget.

* **Recurring Expenses**
  Automatically log recurring costs such as subscriptions, rent, or transport passes on a weekly or monthly basis.

* **Search, Sort & Filter**
  Filter expenses by category or date, and sort them by amount or time for quick analysis.

* **Data Visualization**
  Interactive charts display spending distribution by category, helping users understand where their money goes.

* **Summary Dashboard**
  View total monthly spending, number of expenses, and top spending categories at a glance.

* **Responsive Design**
  Optimized for both desktop and mobile screens using modern UI practices.

---

## 🛠 Tech Stack

| Component | Description             |
| --------- | ----------------------- |
| Frontend  | HTML, CSS (Bootstrap 5) |
| Backend   | Flask (Python)          |
| Database  | SQLite                  |
| Charts    | Chart.js                |

---

## 🚀 Setup Instructions

```bash
git clone https://github.com/red-jpeg/ExpenseHero.git
cd ExpenseHero
flask run
```

---

## 📘 What is ExpenseHero? (Detailed Overview)

ExpenseHero is designed to solve a very real and common problem: **most people do not know exactly where their money goes**. Small, daily expenses such as coffee, transport, subscriptions, or entertainment often go unnoticed, yet over time they accumulate into a significant financial burden. ExpenseHero provides a clear, structured, and user-friendly solution to this problem by transforming raw expense data into meaningful insights.

At its core, ExpenseHero allows users to log every expense they make, including the amount spent, the category it belongs to, and the date it occurred. This simple act of tracking already creates awareness, which is the first step toward better financial habits. By storing this data in a structured SQLite database and processing it through Flask, the application ensures that information is both persistent and fast to access.

One of ExpenseHero’s strongest features is **category-based organization**. Expenses are not just listed; they are grouped into logical categories such as Food, Transport, Entertainment, and Other. Each category is visually distinguished with a unique color, making it easy for users to instantly recognize spending patterns. For example, if Food expenses dominate the dashboard, it becomes visually obvious without even reading numbers. This design choice greatly improves usability and comprehension.

Another major component of ExpenseHero is **budget management**. Users can set monthly budget limits per category, allowing them to define how much they are willing to spend. As expenses accumulate, ExpenseHero continuously compares actual spending with the predefined budget. When spending reaches 80% of the limit, the application displays a warning, encouraging the user to be cautious. If the limit is exceeded, the system clearly marks the category as over budget. This real-time feedback turns ExpenseHero into an active financial assistant rather than a passive logging tool.

ExpenseHero also supports **recurring expenses**, a crucial feature for realistic budgeting. Many expenses, such as subscriptions or transport passes, repeat on a regular basis. Manually adding them every time is both inconvenient and error-prone. By automating recurring entries, ExpenseHero ensures consistency and saves time, while also providing a more accurate picture of monthly spending.

To enhance understanding and analysis, ExpenseHero includes **data visualization** through charts. Pie charts display how spending is distributed across categories, allowing users to quickly identify which areas consume the most money. This visual approach is especially useful for users who struggle with raw numbers, as it turns financial data into intuitive graphical information.

From a technical perspective, ExpenseHero is intentionally built using **simple, reliable technologies**. Flask provides flexibility and readability, SQLite ensures easy setup without complex configuration, and Bootstrap delivers a polished interface. This makes the project ideal not only for personal use but also as a strong portfolio project that demonstrates full-stack development skills, database design, and user-centered thinking.

In summary, ExpenseHero is more than just an expense tracker. It is a practical financial companion that promotes awareness, discipline, and smarter spending decisions. By combining functionality, simplicity, and visual clarity, ExpenseHero empowers users to take control of their financial lives — **one expense at a time**.
