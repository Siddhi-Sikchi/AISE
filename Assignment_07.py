
import google.generativeai as genai


def configure_ai():
    api_key = input("Enter your Gemini API Key: ").strip()

    if not api_key:
        raise ValueError("API key cannot be empty.")

    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")


def get_project_description():
    print("\nEnter project description:")
    description = input().strip()

    if not description:
        raise ValueError("Project description cannot be empty.")

    return description


def generate_document(model, description, document_type):
    prompt = f"""
    You are a professional software requirements analyst.

    Project Description:
    {description}

    Generate the following document:
    {document_type}

    Include relevant details, proper headings,
    functional requirements and non-functional requirements
    wherever applicable.

    Do not invent unclear requirements.
    Mark missing information as assumptions or questions.
    """

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("AI returned an empty response.")

    return response.text


def display_result(result):
    print("\n========== GENERATED DOCUMENT ==========\n")
    print(result)


def save_document(result, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(result)

    print("\nDocument saved successfully as", filename)


def main():
    try:
        model = configure_ai()
        description = get_project_description()

        print("\nChoose document type:")
        print("1. SRS Document")
        print("2. User Stories")
        print("3. Software Documentation")

        choice = input("Enter your choice: ").strip()

        document_types = {
            "1": "Software Requirements Specification (SRS)",
            "2": "User Stories with acceptance criteria",
            "3": "Software Project Documentation"
        }

        if choice not in document_types:
            print("Invalid choice.")
            return

        result = generate_document(
            model,
            description,
            document_types[choice]
        )

        display_result(result)

        filename = {
            "1": "SRS.txt",
            "2": "User_Stories.txt",
            "3": "Software_Documentation.txt"
        }[choice]

        save_document(result, filename)

    except ValueError as error:
        print("Error:", error)
    except Exception as error:
        print("API or network error:", error)


if __name__ == "__main__":
    main()
