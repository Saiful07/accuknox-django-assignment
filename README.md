# AccuKnox Django Trainee Assignment

## Setup Instructions

1. Create virtual environment
   python -m venv venv
   venv\Scripts\activate

2. Install dependencies
   pip install django

3. Run migrations
   python manage.py makemigrations
   python manage.py migrate

4. Start server
   python manage.py runserver

---

## Django Signals – Proof of Behavior

### 1. Synchronous Execution
Django signals execute synchronously by default, demonstrated by blocking behavior using `time.sleep(5)` inside the signal handler.  
The browser response is delayed until the signal finishes execution.

### 2. Same Thread Execution
Signals run in the same thread as the caller.  
This is proven by printing thread IDs using `threading.get_ident()` in both the view and the signal handler, which match exactly.

### 3. Same Database Transaction
Signals participate in the same database transaction by default.  
This is proven using `transaction.atomic()` and a forced exception, which rolls back both the model save and any signal-side effects.

### How to Test
Visit:
http://127.0.0.1:8000/test-signal/

Check the terminal output for execution order, thread IDs, and rollback behavior.

---

## Rectangle Class (Python)

File: rectangle_app/rectangle.py

The Rectangle class:
- Requires length and width during initialization
- Is iterable
- Returns {'length': value} first and {'width': value} second during iteration
