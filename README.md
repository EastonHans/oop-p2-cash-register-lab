# Object Oriented Programming (OOP) Part 2 - Cash Register Lab

Now that we’ve discussed more about object oriented design philosophies and techniques like decorators we will be looking at building more complex objects. In this case we will be building a cash register object to simulate different functions of a cash register for an e-commerce site. 

## Tools & Resources
* [GitHub Repo](https://github.com/learn-co-curriculum/oop-p2-cash-register-lab)
* [Python Classes](https://docs.python.org/3/tutorial/classes.html)

## Instructions

### Set Up

Before we begin coding, let's complete the initial setup for this lesson: 
* Fork and Clone: For this lesson, you will need the following GitHub Repo:
  * Go to the provided GitHub repository link.
  * Fork the repository to your GitHub account.
  * Clone the forked repository to your local machine.
* Open and Run File
  * Open the project in VSCode.
  * Run npm install to install all necessary dependencies.

### Task 1: Define the Problem

Build a model for a cash register
* Build a cash register object
* Add items
* Apply discounts
* Void previous transactions

### Task 2: Determine the Design

Cash Register
* Attributes
  * discount
  * total
  * items
  * previous_transactions
* Methods
  * add_item(item, price, quantity)
  * apply_discount()
  * void_last_transaction()

### Task 3: Develop, Test, and Refine the Code

#### Step 1: Git Feature Branch

* Create a feature branch for your work using git.

#### Step 2: Create a CashRegister class

* ```__init__```:
  * discount
  * Allow for user to input
  * If no input initialize as 0
  * Note that discount is a percentage off of the total cash register price (e.g. a discount of 20 means the customer receives 20% off of their total price)
* ```total```
  * Initialize as 0
* ```items```
  * Initialize as empty array
* ```previous_transactions```
  * Initialize as empty array

#### Step 3: Properties

* Discount:
  * Ensure discount is an integer
  * Ensure that discount is between 0-100 inclusive
  * If not print “Not valid discount”

#### Step 4: Methods

* add_item(item, price, quantity)
  * Add price to total
  * Add item to the items array
  * Add an object to the previous transactions with the item, price and quantity.
* apply_discount()
  * Apply discount as percentage off from total
  * Remove the last item of previous_transaction from array
    * Ensure price reflects correctly
    * Ensure items reflects correctly
  * If no transactions in array print “There is no discount to apply.”
* void_last_transaction()
  * Remove the last item of previous_transaction from the array.
    * Ensure the price reflects correctly.
    * Ensure items reflect correctly.
  * If no transactions are in the array, print “There is no transaction to void.”

#### Step 5: Push feature branch and open a PR on GitHub

* Save, commit, and push your code to GitHub.
* Open a PR on the main branch of your own repo (be sure not to open a PR on the learn-co-curriculum repo).

#### Step 6: Merge to main

* Review the PR and merge your finished code into the main branch.

### Task 4: Document and Maintain

Best Practice documentation steps:

* Add comments to code to explain purpose and logic
  * Clarify intent / functionality of code to other developers
  * Add screenshot of completed work included in Markdown in README.
  * Update README text to reflect the functionality of the application following https://makeareadme.com. 
* Delete any stale branches on GitHub
* Remove unnecessary/commented out code
* If needed, update git ignore to remove sensitive data

## Save your work and push to GitHub

Before you submit your solution, you need to save your progress with git.
1. Add your changes to the staging area by executing git add .
2. Create a commit by executing git commit -m "Your commit message"
3. Push your commits to GitHub by executing git push origin main or git push origin master , depending on the name of your branch (use git branch to check on which branch you are).

## Submission and Grading Criteria

1. Use the rubric in Canvas as a guide for how this lab is graded.
2. Your submission will be automatically scored in CodeGrade, using the most recent commit. Remember to make sure you have pushed your commit to GitHub before submitting your assignment. 
3. You can review your submission in CodeGrade and see your final score in your Canvas gradebook.
4. When you are ready to submit, click the ***Load Lab: Object Oriented Programming (OOP)- Part 2- Cash Register*** button in Canvas to launch CodeGrade.
  * Click on + Create Submission. Connect your repository for this lab.
  * For additional information on submitting assignments in CodeGrade: [Getting Started in Canvas](https://help.codegrade.com/for-students/getting-started/getting-started-in-canvas).

---

## Implementation Complete ✓

### Overview
The CashRegister class has been successfully implemented with all required functionality to simulate a cash register system for an e-commerce platform.

### Features Implemented

#### Class Attributes
- **discount**: Optional discount percentage (0-100). Defaults to 0 if not provided.
- **total**: Running total of all items added to the register. Initialized to 0.
- **items**: List of all items added to the register. Initialized as empty list.
- **previous_transactions**: Record of all transactions for audit/void purposes. Initialized as empty list.

#### Key Methods

**`__init__(discount=0)`**
- Initializes the cash register with an optional discount parameter
- Allows user input or defaults to 0
- Sets up empty lists for items and transactions

**`add_item(item, price, quantity=1)`**
- Adds items to the register with flexible quantity support
- Updates the running total (price × quantity)
- Records items in the items list (duplicated by quantity)
- Stores transaction details including item name, price, and quantity

**`apply_discount()`**
- Applies the discount percentage to the current total
- Prints success message with the new total
- Returns error message if no transactions exist or discount is 0
- Formula: `new_total = total × (1 - discount/100)`

**`void_last_transaction()`**
- Removes the most recent transaction from the register
- Updates total to reflect removed item(s)
- Removes items from the items list
- Prints error message if no transactions exist

#### Discount Property Validation
- Ensures discount value is an integer
- Validates discount is between 0-100 inclusive
- Prints "Not valid discount" if validation fails

### Test Results
All 14 unit tests pass successfully:

```
============================= test session starts =============================
CashRegister in cash_register.py takes one optional argument, a discount, on initialization. PASSED [  7%]
CashRegister in cash_register.py sets an instance variable total to zero on initialization. PASSED [ 14%]
CashRegister in cash_register.py sets an instance variable items to empty list on initialization. PASSED [ 21%]
CashRegister in cash_register.py accepts a title and a price and increases the total. PASSED [ 28%]
CashRegister in cash_register.py also accepts an optional quantity. PASSED [ 35%]
CashRegister in cash_register.py doesn"t forget about the previous total PASSED [ 42%]
CashRegister in cash_register.py applies the discount to the total price. PASSED [ 50%]
CashRegister in cash_register.py prints success message with updated total PASSED [ 57%]
CashRegister in cash_register.py reduces the total PASSED                [ 64%]
CashRegister in cash_register.py prints a string error message that there is no discount to apply PASSED [ 71%]
CashRegister in cash_register.py returns an array containing all items that have been added PASSED [ 78%]
CashRegister in cash_register.py returns an array containing all items that have been added, including multiples PASSED [ 85%]
CashRegister in cash_register.py subtracts the last item from the total PASSED [ 92%]
CashRegister in cash_register.py returns the total to 0.0 if all items have been removed PASSED [100%]

============================= 14 passed in 0.06s ==============================
```

### Code Quality Features
- **Comprehensive Docstrings**: Each method includes clear documentation of purpose, parameters, and behavior
- **Property Validation**: Discount property includes getter/setter with input validation
- **Error Handling**: Appropriate error messages for invalid operations
- **Clean Architecture**: Well-organized code with clear separation of concerns
- **Transaction History**: Maintains audit trail of all transactions for void operations

### Example Usage

```python
# Create a register with 20% discount
register = CashRegister(20)

# Add items
register.add_item("MacBook Air", 1000)
register.add_item("USB Cable", 15, 2)  # Add 2 cables

# Check totals
print(register.total)    # Output: 1030
print(register.items)    # Output: ['MacBook Air', 'USB Cable', 'USB Cable']

# Apply discount
register.apply_discount()  # Applies 20% discount
# Output: After the discount, the total comes to $824.

# Void last transaction if needed
register.void_last_transaction()
```

### Development Process
- **Feature Branch**: Created `feature/implement-cash-register` for development
- **Version Control**: Code committed and merged to main branch
- **Testing**: All tests passing before deployment
- **Documentation**: Complete code comments and README updates

### Files Modified
- [lib/cash_register.py](lib/cash_register.py): Complete CashRegister class implementation (122 lines added)
