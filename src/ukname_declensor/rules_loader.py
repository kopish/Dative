import json
import os
from functools import lru_cache
from typing import Any, Dict, Set
import yaml

PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))
RULES_DIR = os.path.join(os.path.dirname(PACKAGE_DIR), "rules")


class Rules:
	def __init__(self, base_dir: str = RULES_DIR):
		self.base_dir = base_dir
		self.exceptions = self._read_yaml("exceptions.yaml")
		self.indeclinable = set(self._read_yaml("indeclinable.yaml") or [])
		self.firstnames = self._read_yaml("firstnames.yaml") or {}
		self.first_m = self._read_json("firstnames_m.json") or []
		self.first_f = self._read_json("firstnames_f.json") or []
		self.surname_patterns = self._read_yaml("surnames_patterns.yaml") or {}

	def _read_yaml(self, name: str):
		path = os.path.join(self.base_dir, name)
		if not os.path.exists(path):
			return None
		with open(path, "r", encoding="utf-8") as f:
			return yaml.safe_load(f)

	def _read_json(self, name: str):
		path = os.path.join(self.base_dir, name)
		if not os.path.exists(path):
			return None
		with open(path, "r", encoding="utf-8") as f:
			return json.load(f)

	@lru_cache(maxsize=1)
	def genders_corpus(self) -> Dict[str, str]:
		d = {}
		for n in self.first_m or []:
			d[n.lower()] = "m"
		for n in self.first_f or []:
			d[n.lower()] = "f"
		return d

