from app import create_app, db
from app.models import User, Expense, Category, Budget, RecurringExpense
from flask_migrate import Migrate

app = create_app()
migrate = Migrate(app, db)

@app.shell_context_processor
def make_shell_context():
    return dict(db=db, User=User, Expense=Expense, Category=Category, Budget=Budget, RecurringExpense=RecurringExpense)

if __name__ == '__main__':
    app.run(debug=True)
