import argparse
import json

from loader import filter_questions, load_questions, validate_questions


def main():

    parser = argparse.ArgumentParser(
        description="Validate exam questions stored in a JSON file."
    )

    parser.add_argument("file", help="Path to the JSON file")
    parser.add_argument("--subject", help="Filter questions by subject")
    parser.add_argument("--year", type=int, help="Filter questions by year")
    args = parser.parse_args()

    try:
        questions = load_questions(args.file)
    except FileNotFoundError:
        parser.exit(1, message=f"Error: File {args.file} not found.")
    except json.JSONDecodeError as e:
        parser.exit(
            1, message=f"Error: Invalid JSON at line {e.lineno} column {e.colno}"
        )
    except ValueError as e:
        parser.exit(1, message=f"Error: {e}\n")
    valid_questions, invalid_questions = validate_questions(questions)
    for invalid in invalid_questions:
        print(f"Question no. {invalid['index']}:")
        for error in invalid["errors"]:
            field = error["loc"][0]
            message = error["msg"]
            print(f"{field}: {message}")

    filtered_questions = filter_questions(valid_questions, args.subject, args.year)

    print("Filtered Questions:", len(filtered_questions))
    for question in filtered_questions:
        print(question)

    print(f"{'=' * 10} SUMMARY {'=' * 10}")
    print("Total Number of questions: ", len(questions))
    print("Valid Questions: ", len(valid_questions))
    print("Invalid Questions: ", len(invalid_questions))


if __name__ == "__main__":
    main()
