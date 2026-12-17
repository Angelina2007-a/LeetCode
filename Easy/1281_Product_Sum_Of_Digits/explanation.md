
# 1281. Subtract the Product and Sum of Digits of an Integer

## Problem Overview

Given an integer `n`, calculate the product of all its digits and the sum of all its digits.

Finally, return the difference between the product and the sum.

Formula:

```python
Result = Product of Digits - Sum of Digits
```

### Example

```python
n = 234
Output: 15
```

Because:

```text
Digits: 2, 3, 4

Product = 2 * 3 * 4 = 24
Sum     = 2 + 3 + 4 = 9

Result = 24 - 9 = 15
```

---

## Understanding the Problem

We are given an integer and need to separate its individual digits.

We have to perform two operations:

1. Multiply all the digits to calculate the product.
2. Add all the digits to calculate the sum.

Finally, subtract the sum from the product.

Important points:
- Extract each digit from the number.
- Maintain separate variables for product and sum.
- Continue until all digits are extracted.
- Return product - sum.

---

## Approach & Intuition

I used a `while` loop and mathematical operators to extract individual digits without converting the number into a string.

I initialized two variables:

- `product = 1` to store the multiplication of digits.
- `summ = 0` to store the addition of digits.

Inside the while loop, I used the modulo operator (`%`) to extract the last digit of the number.

Then:
- Multiply the extracted digit with `product`.
- Add the extracted digit to `summ`.
- Use integer division (`//`) to remove the last digit from the original number.

The loop continues until `n` becomes zero.

Finally, subtract `summ` from `product` and return the result.

---

## Algorithm

1. Initialize `product = 1`.
2. Initialize `summ = 0`.
3. Start a while loop with the condition `n > 0`.
4. Extract the last digit using `n % 10`.
5. Multiply the digit with `product`.
6. Add the digit to `summ`.
7. Remove the last digit using `n //= 10`.
8. Repeat until `n` becomes zero.
9. Calculate `product - summ`.
10. Return the result.

---

## Code

```python
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        summ = 0
        while n > 0:
            num = n % 10
            product *= num
            summ += num
            n //= 10
        result = product - summ
        return result
```

---

## Code Explanation

### 1. Initialize Variables

```python
product = 1
summ = 0
```

- `product` starts at 1 because 1 is the multiplication identity.
- `summ` starts at 0 because 0 is the addition identity.

### 2. While Loop

```python
while n > 0:
```

The loop continues as long as the number contains digits to process.

### 3. Extract the Last Digit

```python
num = n % 10
```

The modulo operator (`%`) returns the remainder after dividing by 10.

This extracts the last digit of the number.

For example:

```python
234 % 10 = 4
```

### 4. Calculate Product

```python
product *= num
```

Multiplies the extracted digit with the current product.

### 5. Calculate Sum

```python
summ += num
```

Adds the extracted digit to the current sum.

### 6. Remove the Last Digit

```python
n //= 10
```

Integer division by 10 removes the last digit.

For example:

```python
234 // 10 = 23
```

### 7. Calculate Final Result

```python
result = product - summ
return result
```

Subtracts the sum of digits from their product and returns the result.

---

## Dry Run

### Input

```python
n = 234
product = 1
summ = 0
```

| Iteration | n | Extracted digit | Product | Sum |
|---|---:|---:|---:|---:|
| 1 | 234 | 4 | 1 × 4 = 4 | 0 + 4 = 4 |
| 2 | 23 | 3 | 4 × 3 = 12 | 4 + 3 = 7 |
| 3 | 2 | 2 | 12 × 2 = 24 | 7 + 2 = 9 |

After the loop:

```python
product = 24
summ = 9

result = 24 - 9
```

### Final Output

```python
Output: 15
```

---

## Understanding the Important Operators

### 1. Modulo Operator (%)

Extracts the last digit of a number.

```python
234 % 10 = 4
```

### 2. Floor Division (//)

Removes the last digit of a number.

```python
234 // 10 = 23
```

These two operators are commonly used together for digit manipulation problems.

---

## Complexity Analysis

### Time Complexity: O(log n)

The while loop processes one digit in every iteration.

The number of digits in an integer n is approximately log₁₀(n).

Therefore, the time complexity is O(log n).

### Space Complexity: O(1)

Only a fixed number of variables are used:
- product
- summ
- num
- result

No additional data structures are required.

---

## Edge Cases

### 1. Single Digit

```python
n = 5

Product = 5
Sum = 5

Output = 0
```

### 2. Number Containing Zero

```python
n = 105

Product = 1 * 0 * 5 = 0
Sum = 1 + 0 + 5 = 6

Output = -6
```

### 3. All Digits Are the Same

```python
n = 222

Product = 2 * 2 * 2 = 8
Sum = 2 + 2 + 2 = 6

Output = 2
```

---

## Key Takeaway

This problem helps us understand how to extract and process individual digits of a number using mathematical operators.

Important concepts learned:

- Modulo operator (%) to extract the last digit.
- Floor division (//) to remove the last digit.
- While loops for repeated digit processing.
- Accumulating values using multiplication and addition.
- Calculating results using mathematical operations.

**Pattern to Remember:**

Whenever a problem requires processing individual digits of a number, think about using `% 10` to extract a digit and `// 10` to remove it.
