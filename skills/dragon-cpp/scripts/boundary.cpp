// Standalone teaching example. The two versions differ at one boundary.
// Contract: accept a motion if power is at least 10, spend exactly 10 on success.
#include <initializer_list>
#include <iostream>

struct Step {
    bool accepted;
    int remaining;
};

Step move_once(int power, bool strict) {
    const bool go = strict ? power > 10 : power >= 10;
    return {go, go ? power - 10 : power};
}

int main() {
    struct Case { int input; Step expected; };
    constexpr Case cases[] = {{0,{false,0}}, {9,{false,9}}, {10,{true,0}},
                              {11,{true,1}}, {100,{true,90}}};
    int wrong_reference = 0, detected = 0;
    for (const auto& c : cases) {
        for (const bool strict : {false, true}) {
            const auto out = move_once(c.input, strict);
            const bool ok = out.accepted == c.expected.accepted &&
                            out.remaining == c.expected.remaining;
            if (!ok && strict) ++detected;
            if (!ok && !strict) ++wrong_reference;
            std::cout << (strict ? "strict" : "reference") << ' ' << c.input
                      << " accepted=" << out.accepted << " remaining=" << out.remaining
                      << (ok ? " pass" : " mismatch") << '\n';
        }
    }
    return (wrong_reference == 0 && detected == 1) ? 0 : 1;
}
