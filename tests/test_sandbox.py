# Test sandbox detection 
import unittest
import ctypes
import os

class TestSandboxDetection(unittest.TestCase):
    def test_is_sandbox(self):
        # Determine library filename based on OS
        lib_name = "sandbox_detect.dll" if os.name == "nt" else "libsandbox.so"
        lib_path = os.path.join("build", lib_name)

        if os.path.exists(lib_path):
            lib = ctypes.CDLL(lib_path)
            lib.is_sandbox.restype = ctypes.c_int
            result = lib.is_sandbox()
            self.assertIn(result, [0, 1])
        else:
            self.skipTest("Sandbox detection library not found: {}".format(lib_path))

if __name__ == "__main__":
    unittest.main()

