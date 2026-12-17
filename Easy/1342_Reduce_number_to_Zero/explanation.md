
# 1342. Number of Steps to Reduce a Number to Zero

## Problem Overview

Given a non-negative integer `num`, return the number of steps required to reduce it to zero.

In each step:
- If the number is even, divide it by 2.
- If the number is odd, subtract 1 from it.

Repeat these operations until the number becomes zero.

### Example

```python
num = 14
Output: 6
```

Because:

```text
14 → 7 → 6 → 3 → 2 → 1 → 0
```

Total number of steps = 6.

---

## Understanding the Problem

We need to reduce the given number to zero by following two conditions:

1. Even number: Divide it by 2.
2. Odd number: Subtract 1.

Important points:
- Continue until `num` becomes 0.
- Every operation counts as one step.
- Return the total number of steps.

---

## Approach & Intuition

I used a `while` loop to repeatedly perform operations until the number becomes zero.

I initialized a variable `count = 0` to track the total number of steps.

Inside the loop, I used an `if-else` condition:

- If `num % 2 == 0`, the number is even, so divide it by 2 and increment the count.
- Otherwise, the number is odd, so subtract 1 and increment the count.

Once the number reaches zero, the loop stops and returns the count.

---

## Algorithm

1. Initialize `count = 0`.
2. Start a `while` loop with the condition `num > 0`.
3. Check whether the number is even using `num % 2 == 0`.
4. If even:
   - Divide the number by 2.
   - Increment `count` by 1.
5. Otherwise:
   - Subtract 1 from the number.
   - Increment `count` by 1.
6. Repeat until `num` becomes zero.
7. Return `count`.

---

## Code

```python
class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0
        while(num > 0):
            if(num%2 == 0):
                num /=2
                count += 1
            else:
                num -=1
                count += 1
        return count
```

---

## Code Explanation

### 1. Initialize Count

```python
count = 0
```

Creates a variable to count the number of operations.

### 2. While Loop

```python
while(num > 0):
```

The loop continues as long as the number is greater than zero.

### 3. Check Even Number

```python
if(num%2 == 0):
```

The modulo operator `%` checks the remainder.

If the remainder is zero, the number is even.

### 4. Divide by 2

```python
num /= 2
count += 1
```

Divides the number by 2 and increases the step count.

### 5. Handle Odd Number

```python
else:
    num -= 1
    count += 1
```

If the number is odd, subtract 1 and increase the step count.

### 6. Return Result

```python
return count
```

Returns the total number of operations after the number reaches zero.

---

## Dry Run

### Input

```python
num = 14
count = 0
```

| Step | num | Condition | Operation | count |
|---|---:|---|---|---:|
| 1 | 14 | Even | 14 / 2 = 7 | 1 |
| 2 | 7 | Odd | 7 - 1 = 6 | 2 |
| 3 | 6 | Even | 6 / 2 = 3 | 3 |
| 4 | 3 | Odd | 3 - 1 = 2 | 4 |
| 5 | 2 | Even | 2 / 2 = 1 | 5 |
| 6 | 1 | Odd | 1 - 1 = 0 | 6 |

### Final Result

```python
Output: 6
```

The number reaches zero after 6 operations.

---

## Complexity Analysis

### Time Complexity: O(log n)

- Dividing an even number by 2 reduces its value significantly.
- Subtracting 1 from an odd number makes it even, allowing the next operation to divide it by 2.
- Therefore, the number of operations grows logarithmically with the input.

### Space Complexity: O(1)

Only one extra variable `count` is used.

No additional data structures are required.

---

## Edge Cases

### 1. Number is Already Zero

```python
num = 0
Output: 0
```

The while loop does not execute because `num > 0` is false.

### 2. Number is One

```python
num = 1
Output: 1
```

Subtract 1 to reach zero.

### 3. Number is Even

```python
num = 8
Output: 4
```

8 → 4 → 2 → 1 → 0

### 4. Number is Odd

```python
num = 7
Output: 5
```

7 → 6 → 3 → 2 → 1 → 0

---

## Important Code Improvement

In the submitted solution:

```python
num /= 2
```

The `/` operator produces a floating-point value in Python.

For integer problems, it is better to use:

```python
num //= 2
```

This performs integer division and keeps `num` as an integer.

---

## Key Takeaway

The `while` loop is useful when we need to repeat operations until a particular condition becomes false.

The modulo operator (`%`) helps identify whether a number is even or odd.

This problem helps us understand:
- While loops
- If-else conditions
- Modulo operator
- Integer division
- Basic mathematical simulation
