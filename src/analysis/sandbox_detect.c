// Sandbox detection logic 
#include <windows.h>
#include <stdio.h>

int is_sandbox() {
    SYSTEMTIME st;
    GetSystemTime(&st);
    printf("[DEBUG] System year: %d\n", st.wYear);
    if (st.wYear < 2020) {
        printf("[DEBUG] Sandbox detected: System time is too old\n");
        return 1;
    }

    MEMORYSTATUSEX memInfo = {0};
    memInfo.dwLength = sizeof(MEMORYSTATUSEX);
    if (!GlobalMemoryStatusEx(&memInfo)) {
        printf("[DEBUG] GlobalMemoryStatusEx failed: %lu\n", GetLastError());
        return 1;
    }

    printf("[DEBUG] Total physical memory: %llu MB\n", memInfo.ullTotalPhys / (1024 * 1024));
    if (memInfo.ullTotalPhys < 512ULL * 1024 * 1024) {
        printf("[DEBUG] Sandbox detected: Insufficient memory\n");
        return 1;
    }

    return 0;
}

