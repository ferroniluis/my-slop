"""Generate each resolution trace, then independently check the whole case split."""
import argparse
import lzma
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import shutil
import subprocess
import tempfile

from spike_cnf import four_leg_cnf
from check_certificate import main as verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1, help="number of search processes")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    destination = base / "proof"
    destination.mkdir(exist_ok=True)
    count, clauses, branches = four_leg_cnf()
    header = f"p cnf {count} {len(clauses) + 2}\n"
    formula = header + "".join(" ".join(map(str, row)) + " 0\n" for row in clauses)
    with tempfile.TemporaryDirectory(dir=destination) as temp:
        search = Path(temp) / "derive"
        subprocess.run(["c++", "-std=c++17", "-O3", str(base / "derive.cpp"),
                        "-o", str(search)], check=True)

        def prove(case):
            index, (first, second) = case
            filename = f"case_{index:02}.xz"
            input_text = formula + f"{first} 0\n{second} 0\n"
            raw = Path(temp) / f"case_{index:02}.raw"
            with raw.open("wb") as stream:
                subprocess.run([str(search)], input=input_text.encode("ascii"),
                               stdout=stream, check=True)
            with raw.open("rb") as source, lzma.open(Path(temp) / filename, "wb", preset=0) as out:
                shutil.copyfileobj(source, out)
            raw.unlink()
            return filename

        cases = enumerate(product(*branches), 1)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            generated = list(pool.map(prove, cases))
        for filename in generated:
            (Path(temp) / filename).replace(destination / filename)
    verify()


if __name__ == "__main__":
    main()
