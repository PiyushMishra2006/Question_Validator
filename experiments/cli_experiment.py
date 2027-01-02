import argparse

parser = argparse.ArgumentParser(
    description="Validate exam questions stored in a JSON file."
)

parser.add_argument("file", help="Path to the JSON file")
parser.add_argument("--subject", help="Name of the subject of Question", required=False)
parser.add_argument("--year", help="Year of the Question", required=False, type=int)

args = parser.parse_args()

print(args.file)
print(args.subject)
print(args.year)
