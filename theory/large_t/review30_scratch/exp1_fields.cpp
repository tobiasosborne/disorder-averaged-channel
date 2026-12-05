// Regenerate n-exp1's forty benchmark fields and write the central side-81 crops.
#include <iostream>
#include <random>

int main() {
    constexpr int full_side = 105, side = 81, offset = (full_side - side) / 2;
    for (int sample = 0; sample < 40; ++sample) {
        std::seed_seq seeds{231591, sample};
        std::mt19937_64 engine(seeds);
        std::normal_distribution<double> gaussian;
        for (int y = 0; y < full_side; ++y) {
            for (int x = 0; x < full_side; ++x) {
                double field = 2.309 * gaussian(engine);
                if (y >= offset && x >= offset && y < offset + side && x < offset + side) {
                    std::cout.write(reinterpret_cast<const char*>(&field), sizeof(field));
                }
            }
        }
    }
}
