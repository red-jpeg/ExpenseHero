from flask import Blueprint, render_template, request, flash, redirect, url_for, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Expense, Category, Budget, RecurringExpense
from datetime import datetime, date, timedelta
from sqlalchemy import func
from dateutil.relativedelta import relativedelta

bp = Blueprint('routes', __name__)

def process_recurring_expenses(user):
    today = date.today()
    recurring_expenses = RecurringExpense.query.filter_by(author=user).filter(RecurringExpense.next_date <= today).all()

    for re in recurring_expenses:
        expense = Expense(
            description=re.description,
            amount=re.amount,
            date=datetime.combine(re.next_date, datetime.min.time()),
            user_id=user.id,
            category_id=re.category_id
        )
        db.session.add(expense)

        if re.frequency == 'weekly':
            re.next_date += timedelta(weeks=1)
        elif re.frequency == 'monthly':
            re.next_date += relativedelta(months=1)
        elif re.frequency == 'yearly':
            re.next_date += relativedelta(years=1)

    db.session.commit()


@bp.route('/')
@login_required
def dashboard():
    process_recurring_expenses(current_user)

    now = datetime.utcnow()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    monthly_spending = db.session.query(func.sum(Expense.amount)).filter(
        Expense.user_id == current_user.id,
        Expense.date >= start_of_month
    ).scalar() or 0.0

    total_spending = db.session.query(func.sum(Expense.amount)).filter_by(author=current_user).scalar() or 0.0
    expense_count = Expense.query.filter_by(author=current_user).count()

    user_budget = Budget.query.filter_by(author=current_user).first()
    if not user_budget:
        user_budget = Budget(amount=500, author=current_user)
        db.session.add(user_budget)
        db.session.commit()

    budget_amount = user_budget.amount
    budget_progress = (monthly_spending / budget_amount) * 100 if budget_amount > 0 else 0

    category_spending = db.session.query(
        Category.name, Category.color, func.sum(Expense.amount).label('total')
    ).join(Expense).filter(
        Expense.user_id == current_user.id
    ).group_by(Category.name, Category.color).order_by(func.sum(Expense.amount).desc()).all()

    return render_template('dashboard.html', title='Dashboard',
                           monthly_spending=monthly_spending,
                           total_spending=total_spending, expense_count=expense_count,
                           budget_amount=budget_amount, budget_progress=budget_progress,
                           category_spending=category_spending)

@bp.route('/expenses')
@login_required
def manage_expenses():
    page = request.args.get('page', 1, type=int)
    expenses = Expense.query.filter_by(author=current_user).order_by(Expense.date.desc()).paginate(page=page, per_page=10)
    categories = Category.query.filter_by(author=current_user).order_by(Category.name).all()
    return render_template('manage_expenses.html', title='Manage Expenses', expenses=expenses, categories=categories)

@bp.route('/expense/new', methods=['POST'])
@login_required
def add_expense():
    description = request.form.get('description')
    amount = request.form.get('amount')
    category_id = request.form.get('category_id')

    if not description or not amount or not category_id:
        flash('All fields are required.', 'danger')
    else:
        try:
            amount = float(amount)
            expense = Expense(description=description, amount=amount, category_id=category_id, author=current_user)
            db.session.add(expense)
            db.session.commit()
            flash('Expense added successfully!', 'success')
        except ValueError:
            flash('Amount must be a valid number.', 'danger')
    return redirect(url_for('routes.manage_expenses'))

@bp.route('/expense/delete/<int:id>')
@login_required
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    if expense.author != current_user:
        return 403
    db.session.delete(expense)
    db.session.commit()
    flash('Expense deleted.', 'success')
    return redirect(url_for('routes.manage_expenses'))

@bp.route('/categories', methods=['GET', 'POST'])
@login_required
def manage_categories():
    if request.method == 'POST':
        name = request.form.get('name')
        color = request.form.get('color')
        if name:
            category = Category(name=name, color=color, author=current_user)
            db.session.add(category)
            db.session.commit()
            flash('Category added!', 'success')
            return redirect(url_for('routes.manage_categories'))

    categories = Category.query.filter_by(author=current_user).order_by(Category.name).all()
    return render_template('manage_categories.html', title='Manage Categories', categories=categories)

@bp.route('/category/delete/<int:id>')
@login_required
def delete_category(id):
    category = Category.query.get_or_404(id)
    if category.author != current_user:
        return 403

    if category.expenses:
        flash('Cannot delete category with associated expenses.', 'danger')
        return redirect(url_for('routes.manage_categories'))

    db.session.delete(category)
    db.session.commit()
    flash('Category deleted.', 'success')
    return redirect(url_for('routes.manage_categories'))

@bp.route('/recurring', methods=['GET', 'POST'])
@login_required
def manage_recurring():
    if request.method == 'POST':
        description = request.form.get('description')
        amount = request.form.get('amount')
        category_id = request.form.get('category_id')
        frequency = request.form.get('frequency')
        next_date_str = request.form.get('next_date')

        if not all([description, amount, category_id, frequency, next_date_str]):
            flash('All fields are required.', 'danger')
        else:
            try:
                rec_exp = RecurringExpense(
                    description=description,
                    amount=float(amount),
                    category_id=int(category_id),
                    frequency=frequency,
                    next_date=datetime.strptime(next_date_str, '%Y-%m-%d').date(),
                    author=current_user
                )
                db.session.add(rec_exp)
                db.session.commit()
                flash('Recurring expense added!', 'success')
            except ValueError:
                flash('Invalid amount or date.', 'danger')
        return redirect(url_for('routes.manage_recurring'))

    categories = Category.query.filter_by(author=current_user).order_by(Category.name).all()
    recurring_expenses = RecurringExpense.query.filter_by(author=current_user).order_by(RecurringExpense.next_date).all()
    return render_template('manage_recurring.html', title='Recurring Expenses', categories=categories, recurring_expenses=recurring_expenses)

@bp.route('/recurring/delete/<int:id>')
@login_required
def delete_recurring(id):
    rec_exp = RecurringExpense.query.get_or_404(id)
    if rec_exp.author != current_user:
        return 403
    db.session.delete(rec_exp)
    db.session.commit()
    flash('Recurring expense deleted.', 'success')
    return redirect(url_for('routes.manage_recurring'))

@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    budget = Budget.query.filter_by(author=current_user).first()
    if request.method == 'POST':
        username = request.form.get('username')
        if username and username != current_user.username:
            current_user.username = username
            flash('Username updated!', 'success')

        budget_amount = request.form.get('budget')
        try:
            budget.amount = float(budget_amount)
            flash('Budget updated!', 'success')
        except (ValueError, TypeError):
            flash('Invalid budget amount.', 'danger')

        db.session.commit()
        return redirect(url_for('routes.profile'))

    return render_template('profile.html', title='Profile Settings', budget=budget)

@bp.route('/reports')
@login_required
def reports():
    return render_template('reports.html', title='Reports')

@bp.route('/data/category_spending')
@login_required
def category_spending_data():
    data = db.session.query(
        Category.name, Category.color, func.sum(Expense.amount)
    ).join(Expense).filter(
        Expense.user_id == current_user.id
    ).group_by(Category.name, Category.color).all()

    labels = [row[0] for row in data]
    datasets = [{'data': [row[2] for row in data], 'backgroundColor': [row[1] for row in data]}]
    return jsonify({'labels': labels, 'datasets': datasets})

@bp.route('/data/monthly_trends')
@login_required
def monthly_trends_data():
    labels = []
    data = []
    today = date.today()
    for i in range(5, -1, -1):
        # Correct way to get past months
        target_date = today - relativedelta(months=i)
        start_of_month = target_date.replace(day=1)
        end_of_month = (start_of_month + relativedelta(months=1)) - timedelta(days=1)

        monthly_total = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            Expense.date >= start_of_month,
            Expense.date <= end_of_month
        ).scalar() or 0

        labels.append(start_of_month.strftime("%B %Y"))
        data.append(monthly_total)

    return jsonify({'labels': labels, 'datasets': [{'label': 'Monthly Spending', 'data': data, 'borderColor': '#007bff', 'backgroundColor': 'rgba(0, 123, 255, 0.1)'}]})

@bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404
