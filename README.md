# Cpp-projects

Three standalone C++ console exercises for practicing loops, numeric input, and unit conversion. Each program can be compiled and run on its own with a C++17 compiler.

## Build

The following commands use a shell on Linux or macOS and a C++17-compatible `g++` on `PATH`. You can also substitute `clang++` for `g++`.

```bash
mkdir -p build
g++ -std=c++17 -Wall -Wextra -Wpedantic Pattern1.cpp -o build/pattern
g++ -std=c++17 -Wall -Wextra -Wpedantic Sumofdigits.cpp -o build/sum_of_digits
g++ -std=c++17 -Wall -Wextra -Wpedantic TemperatureConverter.cpp -o build/temperature_converter
```

## Run the exercises

### Right-aligned staircase

Run `./build/pattern` and enter a height from 0 to 100. Height 0 prints no rows. Height 3 prints:

```text
  #
 ##
###
```

### Sum of digits

Run `./build/sum_of_digits` and enter a signed 64-bit integer. The minus sign does not contribute to the total. Entering `-9870` prints `The sum of the digits is: 24`.

### Temperature converter

Run `./build/temperature_converter`. Choose 1 for Celsius to Fahrenheit, 2 for Fahrenheit to Celsius, or 0 to quit. End of input also quits the menu. For example, choose 2 and enter `98.6` to get `98.60 Fahrenheit is 37.00 Celsius.`.

Each program prints a message to stderr and exits with status 1 when it receives invalid input.

## Build in VS Code

With the C/C++ extension installed and `g++` on `PATH`, open one of the three `.cpp` files and run **Terminal → Run Build Task**. The task builds the active file alongside its source and uses the `.exe` extension on Windows.

## Test

Use Python 3 to run the checks. The test suite compiles all three programs into a temporary directory with warnings treated as errors and checks their output and exit codes.

```bash
python3 tests/test_programs.py
CXX=clang++ python3 tests/test_programs.py
```

[GitHub Actions](https://github.com/samrudhi-builds/Cpp-projects/actions) runs this suite with GCC and Clang.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

Copyright (c) 2024 Samrudhi B
