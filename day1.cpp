#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string contents;
    std::ifstream f("day1.txt");
    if (!f) {
        std::cerr << "Could not open day1.txt\n";
        return 1;
    }

    std::stringstream buffer;
    buffer << f.rdbuf();
    contents = buffer.str();

    std::cout << contents;
    return 0;
}