"""Quickstart: list leads from a connected Slack account.

Run with DESKLINE_API_KEY set and an end user ID:
    python examples/quickstart.py cons_...
"""

import sys

from deskline_slack import DesklineSlackClient


def main() -> None:
    client = DesklineSlackClient()
    api = client.for_consumer(sys.argv[1])
    for record in api.iterate_leads(limit=50):
        print(record["id"])


if __name__ == "__main__":
    main()
