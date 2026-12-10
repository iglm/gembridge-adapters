import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
class TestAdapters(unittest.TestCase):
    def test_validator_passes(self):
        r = subprocess.run([sys.executable, str(ROOT/'tools'/'validate_adapters.py')], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('documented tools', r.stdout)
if __name__ == '__main__':
    unittest.main()
