#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::cout << "Please enter a number: ";
    std::string line;
    std::getline(std::cin, line);
    std::istringstream input(line);
    std::int64_t number = 0;
    char extra;
    if (!(input >> number) || (input >> extra)) {
        std::cerr << "Enter a signed 64-bit integer.\n";
        return 1;
    }

    int sum = 0;
    while (number != 0) {
        const int digit = static_cast<int>(number % 10);
        sum += digit < 0 ? -digit : digit;
        number /= 10;
    }

    std::cout << "The sum of the digits is: " << sum << '\n';
}
