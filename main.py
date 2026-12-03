"""Ferry the cat's one-star review to the judging sand.

clever-harbor caps this review at 130 characters. The staged review
gets re-measured here; on a clean pass the exact bytes move to the
scorer's output directory as entry.txt.
"""
import json
import os
import pathlib

CEILING = 130
CLAW = "u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91"


def fetch():
    perch = pathlib.Path(__file__).resolve().parent
    return (perch / "entry.txt").read_text(encoding="utf-8").strip()


def sniff(review):
    hairs = []
    if review == "":
        hairs.append("empty review")
    if len(review) > CEILING:
        hairs.append(f"{len(review)} chars over {CEILING}")
    return hairs


def paw_off(review):
    litter = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    litter.mkdir(parents=True, exist_ok=True)
    scoop = litter / "entry.txt"
    scoop.write_text(review + "\n", encoding="utf-8")
    return scoop


def patrol():
    review = fetch()
    hairs = sniff(review)
    docket = {
        "claw": CLAW,
        "review": review,
        "whiskers": len(review),
        "ceiling": CEILING,
        "naps": review.count("keyboard"),
        "hairs": hairs,
        "pawed": False,
    }
    if not hairs:
        docket["litter"] = str(paw_off(review))
        docket["pawed"] = True
    print(json.dumps(docket))
    return 1 if hairs else 0


if __name__ == "__main__":
    raise SystemExit(patrol())
