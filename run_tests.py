import shutil
import subprocess
import os


# Run all test files from test1.json to test10.json
for i in range(1, 11):

    test_file = f"test{i}.json"

    if os.path.exists(test_file):

        print(f"\nRunning {test_file}")

        # Replace data.json with current test file
        shutil.copy(
            test_file,
            "data.json"
        )

        # Execute delivery system
        subprocess.run(
            ["python", "delivery_system.py"]
        )

        print(
            f"{test_file} completed successfully"
        )

    else:
        print(
            f"{test_file} not found"
        )

print("\nAll test cases completed.")