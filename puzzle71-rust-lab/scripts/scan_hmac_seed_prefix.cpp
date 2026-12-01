#include <openssl/hmac.h>
#include <openssl/sha.h>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using u128 = unsigned __int128;
struct KnownKey { unsigned puzzle; u128 value; };

static u128 parse_hex(const std::string& hex) {
    u128 value = 0;
    for (char c : hex) {
        unsigned d;
        if (c >= '0' && c <= '9') d = unsigned(c - '0');
        else if (c >= 'a' && c <= 'f') d = unsigned(c - 'a' + 10);
        else if (c >= 'A' && c <= 'F') d = unsigned(c - 'A' + 10);
        else throw std::runtime_error("invalid hex digit");
        value = (value << 4) | d;
    }
    return value;
}

static std::vector<KnownKey> load_keys(const std::string& path) {
    std::ifstream input(path);
    if (!input) throw std::runtime_error("cannot open reference CSV");
    std::vector<KnownKey> keys;
    std::string line;
    std::getline(input, line);
    while (std::getline(input, line)) {
        if (line.empty()) continue;
        const auto first = line.find(',');
        const auto second = line.find(',', first + 1);
        if (first == std::string::npos || second == std::string::npos)
            throw std::runtime_error("malformed reference CSV row");
        keys.push_back({
            unsigned(std::stoul(line.substr(0, first))),
            parse_hex(line.substr(first + 1, second - first - 1))
        });
    }
    std::sort(keys.begin(), keys.end(),
              [](const auto& a, const auto& b) { return a.puzzle < b.puzzle; });
    if (keys.empty()) throw std::runtime_error("reference CSV is empty");
    return keys;
}

static std::string hex8(uint32_t value) {
    char buffer[9];
    std::snprintf(buffer, sizeof(buffer), "%08x", value);
    return buffer;
}

static std::string hex64(uint64_t value) {
    char buffer[65];
    std::snprintf(buffer, sizeof(buffer), "%064llx",
                  static_cast<unsigned long long>(value));
    return buffer;
}

static bool candidate_matches(const std::vector<KnownKey>& keys,
                              const std::string& seed_text,
                              const std::string& variant) {
    unsigned char key[32];
    const unsigned char* key_ptr =
        reinterpret_cast<const unsigned char*>(seed_text.data());
    int key_len = static_cast<int>(seed_text.size());
    bool use_two_byte_index = (variant == "v1-decimal" ||
                               variant == "v1-hex8" ||
                               variant == "v1-hex64");
    if (variant == "v2-decimal" || variant == "v2-hex8") {
        SHA256(reinterpret_cast<const unsigned char*>(seed_text.data()),
               seed_text.size(), key);
        key_ptr = key;
        key_len = 32;
    } else if (variant == "v2-hex64") {
        auto nibble = [](char c) -> unsigned {
            if (c >= '0' && c <= '9') return unsigned(c - '0');
            if (c >= 'a' && c <= 'f') return unsigned(c - 'a' + 10);
            return unsigned(c - 'A' + 10);
        };
        for (int i = 0; i < 32; ++i)
            key[i] = static_cast<unsigned char>(
                (nibble(seed_text[2 * i]) << 4) | nibble(seed_text[2 * i + 1]));
        key_ptr = key;
        key_len = 32;
    }

    for (const auto& known : keys) {
        unsigned char index[4];
        int index_len;
        if (use_two_byte_index) {
            index[0] = static_cast<unsigned char>((known.puzzle >> 8) & 0xff);
            index[1] = static_cast<unsigned char>(known.puzzle & 0xff);
            index_len = 2;
        } else {
            index[0] = static_cast<unsigned char>((known.puzzle >> 24) & 0xff);
            index[1] = static_cast<unsigned char>((known.puzzle >> 16) & 0xff);
            index[2] = static_cast<unsigned char>((known.puzzle >> 8) & 0xff);
            index[3] = static_cast<unsigned char>(known.puzzle & 0xff);
            index_len = 4;
        }

        unsigned char digest[SHA256_DIGEST_LENGTH];
        unsigned int digest_len = 0;
        if (!HMAC(EVP_sha256(), key_ptr, key_len, index, index_len,
                  digest, &digest_len))
            throw std::runtime_error("HMAC-SHA256 failed");

        u128 low = 0;
        for (int i = 16; i < 32; ++i) low = (low << 8) | digest[i];
        const unsigned bits = known.puzzle - 1;
        const u128 mask = bits ? ((static_cast<u128>(1) << bits) - 1) : 0;
        if ((low & mask) != (known.value & mask)) return false;
    }
    return true;
}

int main(int argc, char** argv) {
    try {
        if (argc != 4) {
            std::cerr << "usage: scan_hmac_seed_prefix <reference.csv> <count> "
                         "<v1-decimal|v1-hex8|v2-decimal|v2-hex8|v1-hex64|v2-hex64>\n";
            return 2;
        }
        const auto keys = load_keys(argv[1]);
        const uint64_t count = std::stoull(argv[2]);
        const std::string variant = argv[3];
        const std::vector<std::string> valid = {
            "v1-decimal", "v1-hex8", "v2-decimal",
            "v2-hex8", "v1-hex64", "v2-hex64"
        };
        if (std::find(valid.begin(), valid.end(), variant) == valid.end())
            throw std::runtime_error("unknown HMAC variant");
        const auto began = std::chrono::steady_clock::now();
        uint64_t hits = 0;
        for (uint64_t seed = 0; seed < count; ++seed) {
            std::string seed_text;
            if (variant == "v1-decimal" || variant == "v2-decimal")
                seed_text = std::to_string(seed);
            else if (variant == "v1-hex8" || variant == "v2-hex8")
                seed_text = hex8(static_cast<uint32_t>(seed));
            else
                seed_text = hex64(seed);
            if (candidate_matches(keys, seed_text, variant)) {
                ++hits;
                std::cout << "candidate_seed=" << seed_text << "\n";
            }
            if ((seed + 1) % 10000000 == 0) {
                const double seconds = std::chrono::duration<double>(
                    std::chrono::steady_clock::now() - began).count();
                std::cerr << "tested=" << seed + 1 << " rate="
                          << ((seed + 1) / seconds) << "/s hits=" << hits << "\n";
            }
        }
        const double seconds = std::chrono::duration<double>(
            std::chrono::steady_clock::now() - began).count();
        std::cout << "variant=" << variant << " tested=" << count
                  << " candidates=" << hits << " seconds=" << seconds
                  << " rate=" << (count / seconds) << "/s\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "error: " << error.what() << "\n";
        return 1;
    }
}
