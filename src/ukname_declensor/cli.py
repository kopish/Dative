import argparse
from .declensor import decline_full_name


def main():
	parser = argparse.ArgumentParser(description="Ukrainian full-name declension")
	parser.add_argument("name", help="Повне ім’я (ПІБ)")
	parser.add_argument("--case", default="all", help="nom/gen/dat/acc/ins/loc/voc/all")
	args = parser.parse_args()

	result = decline_full_name(args.name, case=args.case)
	print(result)
