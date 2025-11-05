import asyncio
import logging
from pathlib import Path
from genlm.control.potential.built_in import LSP

# Set up logging to see the debug messages from our LSP class
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

TEST_FILE_PATH = Path(__file__).parent / "sample_for_lsp.py"
TEST_FILE_CONTENT = TEST_FILE_PATH.read_bytes()

# --- Define a collection of test cases ---
TEST_CASES = [
    {
        "name": "Correct, complete code",
        "code": b"import os\n\ndef my_func():\n    return os.getcwd()",
        "expected_score": 0.0,
    },
    {
        "name": "Code with an undefined variable error",
        "code": b"def my_func():\n    print(undeclared_variable)",
        "expected_score": float("-inf"),
    },
    {
        "name": "Incomplete code (open function signature)",
        "code": b"def my_func(",
        "expected_score": 0.0,  # Should not be penalized by prefix()
    },
    {
        "name": "Incomplete code (if statement with no body)",
        "code": b"def my_func(x):\n    if x > 10:",
        "expected_score": 0.0,  # Should not be penalized by prefix()
    },
    {
        "name": "Syntactically valid code with a type error",
        "code": b"def add(a: int, b: int) -> int:\n    return 'hello'",
        "expected_score": float("-inf"), # Pyright should catch this as an error
    },
    {
        "name": "Empty code",
        "code": b"",
        "expected_score": 0.0,
    },
    {
        "name": "Code with only whitespace",
        "code": b"    \n  ",
        "expected_score": 0.0,
    },
    {
        "name": "Code importing a non-existent module",
        "code": b"import a_module_that_does_not_exist",
        "expected_score": float("-inf"),
    },
    {
        "name": "Full file with a complex error",
        "code": TEST_FILE_CONTENT,
        "expected_score": float("-inf"),
    },
]


async def main():
    print("--- Testing LSP Potential ---")
    potential = None
    try:
        pyright_command = ["pyright-langserver", "--stdio"]
        potential = LSP(lsp_command=pyright_command)
        print(f"Successfully created potential: {potential}")

        for i, case in enumerate(TEST_CASES):
            name = case["name"]
            code = case["code"]
            expected = case["expected_score"]
            print(f"\n[{i+1}] Running test: '{name}'...")

            # We are testing the `prefix` method as it contains the core logic
            score = await potential.prefix(code)

            print(f"--> Code:\n---\n{code.decode(errors='ignore')}\n---")
            print(f"--> Expected Score: {expected}, Got Score: {score}")

            assert score == expected, f"Test '{name}' failed!"
            print(f"--> PASSED")

        print("\n--- All tests passed! ---")

    except FileNotFoundError:
        print("\nERROR: `pyright-langserver` not found.")
        print("Please install it with: `npm i -g pyright`")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
    finally:
        if potential:
            print("Shutting down LSP server...")
            await potential.close()
            print("Shutdown complete.")


if __name__ == "__main__":
    asyncio.run(main())
