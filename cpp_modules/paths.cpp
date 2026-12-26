//
// Created by ziggx on 12/23/26.
//
#include <string>
#include <filesystem>
#include <iostream>
#include <iomanip>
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

std::string get_database_path() {
    return (std::filesystem::path(get_local_directory()) / "database.db").string();
}

std::string get_database_size() {
    uintmax_t file_size = std::filesystem::file_size(get_database_path());
    double new_size = (static_cast<double>(file_size) /  10000);

    std::ostringstream stream;
    stream << std::fixed << std::setprecision(1) << new_size << " MB";

    return stream.str();
}

PYBIND11_MODULE(darkhook, m) {
    m.def("get_local_directory", &get_local_directory);
    m.def("get_database_path", &get_database_path);
    m.def("get_database_size", &get_database_size);
}