# Bug Snippets and Descriptions

## Bug 1 – bug1.py

**Intended Behavior:**

The program should calculate the arithmetic average of a list of numerical values. The function `calculate_average(numbers)` should iterate through all elements, calculate their sum, divide the sum by the number of elements, and return the result.

The function should accept a list of numbers as input. For example, when the input is `[10, 20, 30, 40]`, the expected output should be `25.0`.

The program should execute successfully and display the calculated average.

**Issue Type:** Syntax Error.

**Notes:** The for loop is missing a colon after the loop declaration, which prevents the program from running.

---

## Bug 2 – bug2.js

**Intended Behavior:**

The program should calculate the final price of a product after applying a percentage discount.

The function `calculateDiscount(price, discount)` should accept the original price and discount percentage as arguments. It should subtract the discount amount from the original price and return the discounted price.

For example, if the original price is `100` and the discount is `20%`, the expected result should be `80`.

The program should display the final discounted price in the console.

**Issue Type:** Logical Error.

**Notes:** The function adds the discount amount instead of subtracting it from the original price.

---

## Bug 3 – bug3.cs

**Intended Behavior:**

The program should display a welcome message and handle a username correctly.

The variable `username` should contain a valid string provided by the user. If the username is not empty, the program should display a personalized greeting such as `Hello John`.

If the username is null or empty, the program should display `No username provided.` instead of terminating unexpectedly.

The program should safely handle both valid and missing usernames without throwing an exception.

**Issue Type:** Runtime Exception.

**Notes:** The program accesses the Length property of a null string. This causes a NullReferenceException.

---

## Bug 4 – bug4.py

**Intended Behavior:**

The function `get_last_items(items, n)` should return the last `n` elements of a given list.

It should accept a list and an integer as input. The returned list should contain exactly the requested number of elements, including the final element of the original list.

For example, if the input list is `[1, 2, 3, 4, 5]` and `n` is `3`, the expected output should be `[3, 4, 5]`.

If `n` is equal to the length of the list, the function should return the entire list.

**Issue Type:** Off-by-one Error.

**Notes:** The loop stops before reaching the last index because the range endpoint excludes the specified value.

---

## Bug 5 – bug5.js

**Intended Behavior:**

The function `calculateTotal(prices)` should calculate the total sum of all product prices in an array.

The function should accept an array of numerical prices, add all values together, and return a numerical result.

For example, if the prices are `["10", "20", "30"]`, the program should convert the string values into numbers before performing the calculation. The expected total should be `60`, not `"0102030"`.

The program should display the numerical total in the console.

**Issue Type:** Data Type Misuse.

**Notes:** The array contains string values instead of numbers. JavaScript uses the `+` operator for string concatenation when values are strings.
