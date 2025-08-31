cmake_minimum_required(VERSION 3.10)

project(SecurityResearchLab C)

# Executable for sandbox detection
add_executable(sandbox_detect src/analysis/sandbox_detect.c)
target_link_libraries(sandbox_detect ws2_32 secur32 gdi32 gdiplus)

# Executable for client
add_executable(client src/network/client.c)
target_link_libraries(client ws2_32 secur32 gdi32 gdiplus)

