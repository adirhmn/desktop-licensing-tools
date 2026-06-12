#include <string>
#include <cassert>
#include <algorithm>

bool is_alphanumeric(char c) {
    return (c >= 'a' && c <= 'z') ||
           (c >= 'A' && c <= 'Z') ||
           (c >= '0' && c <= '9');
}

std::string reverse_words(const std::string &str)
{
    std::string result = str;
    size_t i = 0;

    while (i < result.length()) {
        // skip non-alphanumeric chars
        if (!is_alphanumeric(result[i])) {
            i++;
            continue;
        }

        // find word boundary then reverse
        size_t start = i;
        while (i < result.length() && is_alphanumeric(result[i]))
            i++;

        std::reverse(result.begin() + start, result.begin() + i);
    }

    return result;
}

int main()
{
    std::string test_str = "String; 2be reversed...";
    assert(reverse_words(test_str) == "gnirtS; eb2 desrever...");

    // additional test cases
    assert(reverse_words("hello") == "olleh");
    assert(reverse_words("a b c") == "a b c");
    assert(reverse_words("123 456") == "321 654");
    assert(reverse_words("") == "");

    return 0;
}
