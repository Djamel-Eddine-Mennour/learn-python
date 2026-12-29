# Learn Python

A beginner Python programming project developed as part of the Fundamentals of Computer Programming course at WSB University.

## How to Run

Open the terminal in the project directory and execute:

```bash
python3 06-final-project/main.py
```

The program displays a calculator menu. Select an operation by entering its corresponding number.

## Features

- Addition of two numbers.
- Subtraction of two numbers.
- Multiplication of two numbers.
- Division of two numbers.
- Interactive menu using a `while` loop.
- Exit the program by selecting option `0`.
- Error message when dividing by zero.
- Error message for unknown menu options.
- Displays a goodbye message when exiting.

## Limitations

- The program assumes that numbers are entered in the correct format.
- Only numeric menu options are accepted.
- The calculator performs operations on two numbers at a time.
- Division by zero is not allowed.

## Tests

| Operation | Input | Expected result |
|---|---|---|
| Addition | 1, 2, 3, 0 | 5.0 |
| Subtraction | 2, 2, 5, 0 | -3.0 |
| Multiplication | 3, 4, 2.5, 0 | 10.0 |
| Division | 4, 9, 2, 0 | 4.5 |
| Division by zero | 4, 1, 0, 0 | Error message containing "zero" |
| Unknown option | 7, 0 | Unknown option message |
| Several operations | 1, 2, 3, 3, 4, 2.5, 0 | 5.0 and 10.0 |
| Exit | 0 | Goodbye message and program termination |

The program was tested using the test cases provided in the course.