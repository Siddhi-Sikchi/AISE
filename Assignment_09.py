
import google.generativeai as genai


def configure_ai():
    api_key = input("Enter your Gemini API Key: ").strip()

    if not api_key:
        raise ValueError("API key cannot be empty.")

    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")


def get_source_code():
    print("\nEnter source code.")
    print("Type END on a new line to finish:")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    code = "\n".join(lines)

    if not code.strip():
        raise ValueError("Source code cannot be empty.")

    return code


def generate_unit_tests(model, code):
    prompt = f"""
    You are a software testing expert.

    Analyze the following source code:

    {code}

    Generate unit test cases covering:
    1. Normal inputs
    2. Boundary conditions
    3. Invalid inputs
    4. Edge cases
    5. Expected outputs

    Use Python unittest framework.
    Provide complete executable test code.
    Mention the expected result of each test.
    """

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("AI returned an empty test response.")

    return response.text


def detect_bugs(model, code):
    prompt = f"""
    Act as an expert software tester.

    Find bugs in the following source code:

    {code}

    Identify:
    1. Syntax errors
    2. Logical errors
    3. Runtime errors
    4. Boundary condition problems
    5. Invalid input handling problems

    Explain each bug and suggest a correction.
    If no bugs are found, clearly mention that.
    """

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("AI returned an empty bug analysis.")

    return response.text


def display_result(title, result):
    print("\n==========", title, "==========\n")
    print(result)


def save_result(filename, content):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

    print("\nSaved successfully as", filename)


def main():
    try:
        model = configure_ai()
        code = get_source_code()

        test_cases = generate_unit_tests(model, code)
        display_result("GENERATED UNIT TEST CASES", test_cases)
        save_result("unit_tests.txt", test_cases)

        bug_report = detect_bugs(model, code)
        display_result("BUG DETECTION REPORT", bug_report)
        save_result("bug_report.txt", bug_report)

    except ValueError as error:
        print("Error:", error)
    except Exception as error:
        print("API or network error:", error)


if __name__ == "__main__":
    main()
