"""`cw.py --help` explains every command."""
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "skills/canonwright/scripts/cw.py"


class HelpTest(unittest.TestCase):
    def test_help_explains_every_command(self):
        """Someone who reads only the help, a person or an agent, must not have to guess."""
        env = dict(os.environ, PYTHONIOENCODING="cp1252", COLUMNS="100")  # the console of a Windows machine

        def bare(*group):
            r = subprocess.run([sys.executable, str(TOOL), *group, "--help"], capture_output=True, timeout=60, env=env)
            text = r.stdout.decode("cp1252")
            self.assertEqual(r.returncode, 0, r.stderr.decode("cp1252", "replace"))
            names = re.search(r"\{([\w,-]+)\}", text).group(1).split(",")
            line = r"(?m)^ +%s\b(?:.*  +\S|[^\n]*\n {8,}\S)"
            return [" ".join([*group, n]) for n in names if not re.search(line % re.escape(n), text)]

        self.assertEqual(sum(([*bare(*g)] for g in ((),)), []), [])


if __name__ == "__main__":
    unittest.main()
