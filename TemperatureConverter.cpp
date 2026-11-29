#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

double celsius_to_fahrenheit(double celsius) {
    return celsius * 1.8 + 32.0;
}

double fahrenheit_to_celsius(double fahrenheit) {
    return (fahrenheit - 32.0) * (5.0 / 9.0);
}

int main() {
    std::cout << "Temperature converter\n"
              << "1. Celsius to Fahrenheit\n"
              << "2. Fahrenheit to Celsius\n"
              << "0. Exit\n";

    std::string line;
    while (true) {
        std::cout << "Enter choice: ";
        if (!std::getline(std::cin, line)) {
            break;
        }

        std::istringstream choice_input(line);
        int choice = 0;
        char extra;
        if (!(choice_input >> choice) || (choice_input >> extra) || choice < 0 || choice > 2) {
            std::cerr << "Choose 0, 1, or 2.\n";
            return 1;
        }
        if (choice == 0) {
            break;
        }

        const bool from_celsius = choice == 1;
        const char* source = from_celsius ? "Celsius" : "Fahrenheit";
        const char* destination = from_celsius ? "Fahrenheit" : "Celsius";
        std::cout << "Enter a temperature in " << source << ": ";
        if (!std::getline(std::cin, line)) {
            std::cerr << "Enter a finite temperature, such as -12.5.\n";
            return 1;
        }

        std::istringstream temperature_input(line);
        double value = 0.0;
        if (!(temperature_input >> value) || (temperature_input >> extra) || !std::isfinite(value)) {
            std::cerr << "Enter a finite temperature, such as -12.5.\n";
            return 1;
        }

        const double converted = from_celsius ? celsius_to_fahrenheit(value) : fahrenheit_to_celsius(value);
        if (!std::isfinite(converted)) {
            std::cerr << "The converted temperature is outside the numerical range.\n";
            return 1;
        }

        std::cout << std::fixed << std::setprecision(2) << value << ' ' << source
                  << " is " << converted << ' ' << destination << ".\n";
    }
}
