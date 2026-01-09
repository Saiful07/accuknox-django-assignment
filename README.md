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

4. Start development server

python manage.py runserver

--------------------------------------------------

## Django Signals – Proof of Behavior

### 1. Synchronous Execution

Django signals execute synchronously by default.
This is demonstrated by placing time.sleep(5) inside the signal handler.
The browser response is delayed by 5 seconds, proving that the request waits until the signal finishes execution.

--------------------------------------------------

### 2. Same Thread Execution

Django signals run in the same thread as the caller.
This is proven by printing thread IDs using threading.get_ident() in both the view and the signal handler.

The thread IDs printed in the terminal match exactly.

--------------------------------------------------

### 3. Same Database Transaction

Django signals participate in the same database transaction by default.
This is proven using transaction.atomic() along with a forced exception.

When the exception is raised, both the model save and signal execution are rolled back, confirming that the signal runs within the same transaction.

--------------------------------------------------

### How to Test Django Signals

Visit the following URL in the browser:

http://127.0.0.1:8000/test-signal/

The browser will display:

Check console output

Check the terminal output for execution order, thread IDs, and rollback behavior.

--------------------------------------------------

### Example Terminal Output

---- VIEW START ----
View thread ID: 17120
---- SIGNAL START ----
Signal thread ID: 17120
---- SIGNAL END ----
Exception: Forcing rollback
---- VIEW END ----

--------------------------------------------------

## Rectangle Class (Python)

File: rectangle_app/rectangle.py

The Rectangle class:
- Requires length and width during initialization
- Is iterable
- Returns {'length': value} first and {'width': value} second when iterated

--------------------------------------------------

### Usage Example

from rectangle_app.rectangle import Rectangle

rect = Rectangle(10, 5)
for item in rect:
    print(item)

Output:

{'length': 10}
{'width': 5}

--------------------------------------------------

## Notes

This project demonstrates:
- Django signal execution behavior
- Thread and transaction participation of signals
- A custom iterable Python class

All requirements mentioned in the assignment have been implemented and verified.
