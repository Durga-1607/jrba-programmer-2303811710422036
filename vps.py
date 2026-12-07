
# AI-assisted (ChatGPT), checked and tested by me.

import argparse
import csv
import json
import sys
from pathlib import Path

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


def load_bookings(path):
    """Load valid bookings into a Hub and collect rejected rows."""
    hub = Hub("Trichy Hub")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            line_number = reader.line_num

            # Skip the header and empty lines.
            if line_number == 1 or not row or all(not value.strip() for value in row):
                continue

            # Remove extra spaces.
            row = [value.strip() for value in row]

            # Check the number of columns.
            if len(row) != 5:
                rejected.append({
                    "line": line_number,
                    "reason": "Expected exactly 5 values"
                })
                continue

            parcel_id, sender, destination, weight_text, service = row

            # Convert weight into a number.
            try:
                weight_kg = float(weight_text)
            except ValueError:
                rejected.append({
                    "line": line_number,
                    "reason": "Weight must be a number"
                })
                continue

            # Create and add the parcel.
            try:
                parcel = make_parcel(
                    parcel_id, sender, destination, weight_kg, service
                )
                hub.add(parcel)
            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected


def command_summary(args):
    """Display booking summary."""
    hub, rejected = load_bookings(args.file)

    total_charge = sum(parcel.charge() for parcel in hub)

    service_counts = {
        "express": 0,
        "fragile": 0,
        "standard": 0
    }

    for parcel in hub:
        service_counts[parcel.service] += 1

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {total_charge}")
    print(
        "By service: "
        f"express={service_counts['express']}, "
        f"fragile={service_counts['fragile']}, "
        f"standard={service_counts['standard']}"
    )

    return 0


def command_export(args):
    """Export valid bookings and rejected rows to JSON."""
    hub, rejected = load_bookings(args.file)

    total_charge = sum(parcel.charge() for parcel in hub)

    output = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": total_charge,
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print(f"Wrote {args.output} ({len(hub)} parcels)")
    return 0


def command_route(args):
    """Find the shortest route between two towns."""

    with open(args.roads, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        rows = [
            (row["from"], row["to"], float(row["km"]))
            for row in reader
        ]

    graph = build_graph(rows)

    distance, towns = shortest_route(
        graph, args.start, args.end
    )

    if distance is None:
        print(f"No route from {args.start} to {args.end}")
        return 0

    print(f"{' -> '.join(towns)} ({distance:g} km)")
    return 0


def main(argv=None):
    """Run the VPS command-line application."""

    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Summary command.
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("file")
    summary_parser.set_defaults(func=command_summary)

    # Export command.
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("file")
    export_parser.add_argument("output")
    export_parser.set_defaults(func=command_export)

    # Route command.
    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv"
    )
    route_parser.set_defaults(func=command_route)

    args = parser.parse_args(argv)

    try:
        return args.func(args)

    except FileNotFoundError as error:
        print(
            f"Error: file not found: {error.filename}",
            file=sys.stderr
        )
        return 1

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
