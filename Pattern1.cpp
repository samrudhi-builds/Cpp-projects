#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::istringstream input(line);
    int height = 0;
    char extra;
    if (!(input >> height) || (input >> extra) || height < 0 || height > 100) {
        std::cerr << "Enter an integer from 0 to 100.\n";
        return 1;
    }

    for (int row = 1; row <= height; ++row) {
        for (int column = row; column < height; ++column) {
            std::cout << ' ';
        }
        for (int column = 0; column < row; ++column) {
            std::cout << '#';
        }
        std::cout << '\n';
    }
}
