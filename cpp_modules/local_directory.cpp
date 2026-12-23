//
// Created by ziggx on 12/23/26.
//
#include <string>
#include <filesystem>
#include <pybind11/pybind11.h>

std::string get_local_directory() {
    std::string local_directory;

#if defined(_WIN32)
    local_directory = std::string(getenv("APPDATA")) + "\\darkhook";
#elif defined(__linux__)
    local_directory = std::string(getenv("HOME")) + "/.local/share/darkhook";
#endif
    std::filesystem::create_directory(local_directory);
    return local_directory;
}

PYBIND11_MODULE(darkhook, m) {
    m.def("get_local_directory", &get_local_directory);
}