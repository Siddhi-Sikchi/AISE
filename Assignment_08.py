
import google.generativeai as genai


def configure_ai():
    api_key = input("Enter your Gemini API Key: ").strip()

    if not api_key:
        raise ValueError("API key cannot be empty.")

    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")


def get_user_input():
    print("\nEnter your programming requirement:")
    requirement = input().strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

    language = input("Enter programming language: ").strip()

    if not language:
        raise ValueError("Programming language cannot be empty.")

    return requirement, language


def generate_code(model, requirement, language):
    prompt = f"""
    Generate clean and readable {language} source code
    for the following requirement:

    {requirement}

    Requirements:
    - Write complete executable code.
    - Handle invalid inputs and edge cases.
    - Use functions wherever appropriate.
    - Include comments where necessary.
    - Return code only.
    """

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("AI returned an empty code response.")

    return response.text


def review_code(model, code, language):
    prompt = f"""
    Act as an experienced {language} code reviewer.

    Review the following source code:

    {code}

    Check for:
    1. Syntax errors
    2. Logical errors
    3. Security issues
    4. Performance problems
    5. Code quality and readability

    Suggest corrections and provide an improved version.
    Clearly mention if no issues are found.
    """

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("AI returned an empty review.")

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
        requirement, language = get_user_input()

        code = generate_code(model, requirement, language)
        display_result("GENERATED SOURCE CODE", code)
        save_result("generated_code.txt", code)

        choice = input("\nDo you want an AI code review? (yes/no): ")
        choice = choice.strip().lower()

        if choice == "yes":
            review = review_code(model, code, language)
            display_result("AI CODE REVIEW", review)
            save_result("code_review.txt", review)

        elif choice != "no":
            print("Invalid choice. Code review skipped.")

    except ValueError as error:
        print("Error:", error)
    except Exception as error:
        print("API or network error:", error)


if __name__ == "__main__":
    main()
