import hashlib
import os

EXPECTED_BYTES = 112
EXPECTED_SHA256 = "e1f5dd6ad553015f8991feb9bf96e1526e9a60c70c0198c1e71f85e6c98f72eb"

LINE = (
    "My alarm rang at seven, but my bed whispered 'five more minutes' "
    "in my mother's voice, and I was raised to obey."
)


def main():
    assert 1 <= len(LINE) <= 120
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
