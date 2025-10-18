import asyncio
from genlm.control.potential.built_in import LSP

# --- Code snippets to test ---
# This has an undefined variable, which a linter should catch as an error.

BAD_CODE = b"import os\n\ndef my_func():\n    print(undeclared_variable)"

# This code is syntactically and semantically correct.
GOOD_CODE = b"import os\n\ndef my_func():\n    print(os.getcwd())"


async def main():
    print("--- Testing LSP Potential ---")
    potential = None
    try:
        pyright_command = ["pyright-langserver", "--stdio"]
        potential = LSP(lsp_command=pyright_command)
        print(f"Successfully created potential: {potential}")
        # Test 1: Good code
        print("\n[1] Testing with correct code...")
        score_good = await potential.prefix(GOOD_CODE)
        print(f"--> Score for good code: {score_good}")
        assert score_good == 0.0

        # Test 2: Bad code with an error
        print("\n[2] Testing with incorrect code (undefined variable)...")
        score_bad = await potential.prefix(BAD_CODE)
        print(f"--> Score for bad code: {score_bad}")
        assert score_bad == float("-inf")
        print("\n--- All tests passed! ---")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if potential:
            await potential.close()  # Ensure the server is always closed


if __name__ == "__main__":
    asyncio.run(main())
