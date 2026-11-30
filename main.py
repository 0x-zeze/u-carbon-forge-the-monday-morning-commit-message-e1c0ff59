# Candidate commit messages (3-beat structure: concrete tool -> misuse -> reversal/category error):
# 1. revert: my 48h-idle terraform cron destroyed prod payroll Monday at 08:00 and deleted my IAM user for taking the weekend off
# 2. fix(ci): cap auto-rollback after Monday's 9am login spike failed one healthcheck and it git-reverted prod back to our 2021 "coming soon" page
# 3. revert: unhook CI's orphan-code reaper from HR after Monday's offboarding sync made git blame delete prod auth along with Dave's badge
# 4. revert: turn off CI's expiring-TODO linter after it obeyed a 2019 "# TODO: remove by Monday" at 09:00, deleted prod auth, and logged zero tech debt
# 5. revert: point Monday's chaos kubectl cron back at staging after it killed prod checkout at 09:00 and graded us 100% healthy on zero failed orders

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_MESSAGE_LENGTH = 1
MAX_MESSAGE_LENGTH = 200

COMMIT_MESSAGE = (
    "revert: my 48h-idle terraform cron destroyed prod payroll Monday at 08:00 "
    "and deleted my IAM user for taking the weekend off"
)


def main() -> None:
    if not COMMIT_MESSAGE.strip() or not (
        MIN_MESSAGE_LENGTH <= len(COMMIT_MESSAGE) <= MAX_MESSAGE_LENGTH
    ):
        raise ValueError(
            f"Commit message must be {MIN_MESSAGE_LENGTH}-{MAX_MESSAGE_LENGTH} "
            f"non-empty characters, got {len(COMMIT_MESSAGE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(COMMIT_MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
