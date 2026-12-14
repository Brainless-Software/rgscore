import argparse
import sys
from importlib import resources
from pathlib import Path

from rgscore.model.addrmap import AddrMap


def main():
    parser = argparse.ArgumentParser(description="Validates regList/addrMap json files.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-s", "--show-schema", action="store_true", help="Prints out json schema used to validate input file"
    )
    group.add_argument("regListFile", nargs="?", help="Positional argument: regList/addrMap file to validate")
    args = parser.parse_args()
    try:
        if args.show_schema:
            print(resources.files("rgscore").joinpath("model/addrMap-schema.json").read_text())
        elif args.regListFile is None:
            parser.print_help()
        else:
            input_file = Path(args.regListFile)
            AddrMap.new_instance_from_file(args.regListFile, validate_schema=True)
            print(f"{input_file} - VALID")
        sys.exit(0)
    except Exception as ex:
        print(f"Error: {ex}")
        sys.exit(1)


if __name__ == "__main__":
    main()
