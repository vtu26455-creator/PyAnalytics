
import argparse
from tracker import ExpenseTracker


def main():
    tracker = ExpenseTracker()

    parser = argparse.ArgumentParser(
        description="PyAnalytics - Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from CSV"
    )
    import_parser.add_argument("path", help="CSV file path")

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="Show expense summary"
    )
    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )
    add_parser.add_argument("--date", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", required=True, type=float)

    args = parser.parse_args()

    try:
        if args.command == "import":
            tracker.import_csv(args.path)

        elif args.command == "summary":
            if args.month:
                import re
                if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", args.month):
                    raise ValueError("Month must be in YYYY-MM format.")

            tracker.show_summary(args.month)

        elif args.command == "add":
            tracker.add_expense(
                args.date,
                args.category,
                args.description,
                args.amount
            )

    except (ValueError, OSError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
