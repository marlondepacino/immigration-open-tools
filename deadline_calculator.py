"""A simple immigration deadline tracking utility."""

from datetime import date


def days_remaining(deadline):
    target = date.fromisoformat(deadline)
    return (target - date.today()).days


def main():
    print("Immigration Deadline Calculator")
    print("Enter your deadline in YYYY-MM-DD format.")

    try:
        deadline = input("Deadline: ").strip()
        remaining = days_remaining(deadline)

        if remaining > 0:
            print(f"Days remaining: {remaining}")
        elif remaining == 0:
            print("Your deadline is today.")
        else:
            print(f"Deadline passed {-remaining} days ago.")

    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")

    print("For informational use only, not legal advice.")


if __name__ == "__main__":
    main()
