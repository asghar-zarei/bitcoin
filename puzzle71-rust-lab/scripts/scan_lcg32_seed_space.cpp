#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using u128 = unsigned __int128;

struct KnownKey {
    unsigned puzzle;
    u128 value;
};

static u128 parse_hex(const std::string& hex) {
    u128 value = 0;
    for (char c : hex) {
        unsigned digit;
        if (c >= '0' && c <= '9') digit = unsigned(c - '0');
        else if (c >= 'a' && c <= 'f') digit = unsigned(c - 'a' + 10);
        else if (c >= 'A' && c <= 'F') digit = unsigned(c - 'A' + 10);
        else throw std::runtime_error("invalid hex digit");
        value = (value << 4) | digit;
    }
    return value;
}

static std::vector<KnownKey> load_keys(const std::string& path) {
    std::ifstream input(path);
    if (!input) throw std::runtime_error("cannot open reference CSV: " + path);
    std::vector<KnownKey> keys;
    std::string line;
    std::getline(input, line); // header
    while (std::getline(input, line)) {
        if (line.empty()) continue;
        const auto first = line.find(',');
        const auto second = line.find(',', first + 1);
        if (first == std::string::npos || second == std::string::npos)
            throw std::runtime_error("malformed reference CSV row");
        const unsigned puzzle = unsigned(std::stoul(line.substr(0, first)));
        const std::string hex = line.substr(first + 1, second - first - 1);
        keys.push_back({puzzle, parse_hex(hex)});
    }
    std::sort(keys.begin(), keys.end(),
              [](const auto& a, const auto& b) { return a.puzzle < b.puzzle; });
    if (keys.empty()) throw std::runtime_error("reference CSV has no keys");
    for (std::size_t i = 1; i < keys.size(); ++i)
        if (keys[i - 1].puzzle == keys[i].puzzle)
            throw std::runtime_error("duplicate puzzle number");
    return keys;
}

struct Lcg32 {
    uint32_t state;
    explicit Lcg32(uint32_t seed) : state(seed) {}
    inline uint32_t next() {
        state = state * 1664525u + 1013904223u;
        return state;
    }
};

static inline u128 low_128(const uint32_t words[8]) {
    u128 value = 0;
    // Rust Packing::Be: eight u32 outputs in big-endian order.
    // The low 128 bits are the final four words.
    for (int i = 4; i < 8; ++i) value = (value << 32) | words[i];
    return value;
}

static bool matches_catalog(uint32_t seed, const std::vector<KnownKey>& keys,
                            unsigned skip) {
    Lcg32 generator(seed);
    for (unsigned i = 0; i < skip * 8; ++i) (void)generator.next();

    std::size_t key_index = 0;
    const unsigned max_puzzle = keys.back().puzzle;
    for (unsigned puzzle = 1; puzzle <= max_puzzle; ++puzzle) {
        uint32_t words[8];
        for (auto& word : words) word = generator.next();

        if (key_index < keys.size() && keys[key_index].puzzle == puzzle) {
            const unsigned bits = puzzle - 1;
            const u128 mask = bits == 0 ? 0 : (static_cast<u128>(1) << bits) - 1;
            if ((low_128(words) & mask) != (keys[key_index].value & mask))
                return false;
            ++key_index;
        }
    }
    return key_index == keys.size();
}

int main(int argc, char** argv) {
    try {
        if (argc < 4 || argc > 5) {
            std::cerr << "usage: scan_lcg32_seed_space <reference.csv> <start> <count> [skip]\n";
            return 2;
        }
        const auto keys = load_keys(argv[1]);
        const uint64_t start = std::stoull(argv[2]);
        const uint64_t count = std::stoull(argv[3]);
        const unsigned skip = argc == 5 ? unsigned(std::stoul(argv[4])) : 0;
        constexpr uint64_t seed_space = uint64_t(1) << 32;
        if (count == 0 || start >= seed_space || count > seed_space - start)
            throw std::runtime_error("requested range is outside the 32-bit seed space");

        const auto began = std::chrono::steady_clock::now();
        uint64_t hits = 0;
        for (uint64_t offset = 0; offset < count; ++offset) {
            const uint32_t seed = static_cast<uint32_t>(start + offset);
            if (matches_catalog(seed, keys, skip)) {
                ++hits;
                std::cout << "candidate_seed=" << seed << "\n";
            }
            if ((offset + 1) % 100000000 == 0) {
                const double seconds = std::chrono::duration<double>(
                    std::chrono::steady_clock::now() - began).count();
                std::cerr << "tested=" << (offset + 1)
                          << " rate=" << ((offset + 1) / seconds)
                          << "/s candidates=" << hits << "\n";
            }
        }
        const double seconds = std::chrono::duration<double>(
            std::chrono::steady_clock::now() - began).count();
        std::cout << "model=lcg32 packing=be skip=" << skip
                  << " start=" << start << " tested=" << count
                  << " candidates=" << hits
                  << " seconds=" << seconds
                  << " rate=" << (count / seconds) << "/s\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "error: " << error.what() << "\n";
        return 1;
    }
}
