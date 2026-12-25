"""Test the executable analogue; HOL4 establishes a general theorem."""
import itertools


def approved_count(batch):
    return len([entry for entry in batch if entry])


def main():
    checked = 0
    for n in range(13):
        for batch in itertools.product((False, True), repeat=n):
            direct = sum(batch)
            assert approved_count(batch) == direct
            for split in range(n + 1):
                assert approved_count(batch[:split]) + approved_count(batch[split:]) == direct
                checked += 1
    assert approved_count([True, False, False, False, True]) == 2
    print(f"approval count example=2; split fixtures={checked}")


if __name__ == "__main__":
    main()
