# Bug Snippets and Descriptions

## Bug 1 – bug1.py

**Intended Behavior:** Calculate and return the average of a list of numbers.

**Issue Type:** Syntax Error.

**Notes:** The for loop is missing a colon, causing a syntax error.

## Bug 2 – bug2.js

**Intended Behavior:** Calculate the final price after applying a discount.

**Issue Type:** Logical Error.

**Notes:** The function adds the discount instead of subtracting it from the original price.

## Bug 3 – bug3.cs

**Intended Behavior:** Display a welcome message using the username.

**Issue Type:** Runtime Exception.

**Notes:** The username variable is null. Accessing its Length property causes a NullReferenceException.

## Bug 4 – bug4.py

**Intended Behavior:** Return the last n items of a list.

**Issue Type:** Off-by-one Error.

**Notes:** The loop stops one position too early and does not include the last element.

## Bug 5 – bug5.js

**Intended Behavior:** Calculate the sum of all prices in an array.

**Issue Type:** Data Type Misuse.

**Notes:** The prices are stored as strings instead of numbers, so the + operator concatenates them.
