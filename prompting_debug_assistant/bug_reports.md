# Structured Bug Reports

## Bug Report 1 – bug1.py

- **File Name:** bug1_fixed.py
- **Bug Summary:** The program had a syntax error and could not calculate the arithmetic average.
- **Root Cause:** A missing colon (`:`) after the function definition caused a syntax error.
- **Resolution:**
  - **AI Suggestion:** Added the missing colon and corrected the function structure.
  - **Manual Edits:** No additional manual code changes were required.
  - **Before:** `def calculate_average(numbers)`
  - **After:** `def calculate_average(numbers):`
- **Lessons Learned:** Python function definitions must end with a colon. Syntax should be checked before running a program.

## Bug Report 2 – bug2.js

- **File Name:** bug2_fixed.js
- **Bug Summary:** The discount calculation returned an incorrect final price.
- **Root Cause:** The program added the discount amount instead of subtracting it from the original price.
- **Resolution:**
  - **AI Suggestion:** Changed the calculation to subtract the discount percentage from the original price.
  - **Manual Edits:** No additional manual code changes were required.
  - **Before:** `price + (price * discount / 100)`
  - **After:** `price - (price * discount / 100)`
- **Lessons Learned:** Mathematical operations must match the intended business logic. Test cases help identify incorrect calculations.

## Bug Report 3 – bug3.cs

- **File Name:** bug3_fixed.cs
- **Bug Summary:** The program could cause a NullReferenceException when the username was null.
- **Root Cause:** The original code accessed the Length property without checking whether the username was null.
- **Resolution:**
  - **AI Suggestion:** Used `string.IsNullOrEmpty()` to check the username before accessing it.
  - **Manual Edits:** No additional manual code changes were required.
  - **Before:** Accessing `username.Length` without a null check.
  - **After:** `if (!string.IsNullOrEmpty(username))`
- **Lessons Learned:** Always validate user input and check for null or empty values before accessing object properties.

## Bug Report 4 – bug4.py

- **File Name:** bug4_fixed.py
- **Bug Summary:** The function returned an incorrect selection of the last n elements from a list.
- **Root Cause:** An off-by-one error caused the starting index to be calculated incorrectly.
- **Resolution:**
  - **AI Suggestion:** Corrected the starting index to `len(items) - n`.
  - **Manual Edits:** No additional manual code changes were required.
  - **Before:** An incorrect starting index that skipped an element.
  - **After:** `start = len(items) - n`
- **Lessons Learned:** Index calculations require careful testing. Test different values of n to avoid off-by-one errors.

## Bug Report 5 – bug5.js

- **File Name:** bug5_fixed.js
- **Bug Summary:** The program returned a concatenated string instead of the numerical sum of prices.
- **Root Cause:** JavaScript treated the input values as strings, so the `+` operator performed string concatenation.
- **Resolution:**
  - **AI Suggestion:** Converted each string value to a number using `Number()`.
  - **Manual Edits:** No additional manual code changes were required.
  - **Before:** `total = total + prices[i]`
  - **After:** `total = total + Number(prices[i])`
- **Lessons Learned:** Data types are important in JavaScript. Convert string values to numbers before performing arithmetic operations.

## Conclusion

All five bugs were corrected using AI-generated suggestions. The corrected programs were checked with test cases to verify their expected behavior. This task demonstrated the importance of debugging, input validation, correct data types, syntax checking, and testing.
