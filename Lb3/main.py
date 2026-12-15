from collections import defaultdict
from pprint import pprint


def report(expected: set[tuple[str, str]], actual: list[dict[str, str | int]]) -> dict[str, dict]:

    result: defaultdict[str, dict] = defaultdict(dict)

    actual_logs_servers = {(log["server"], log["service"]) for log in actual}

    result["missing"] = expected - actual_logs_servers
    result["unexpected"] = actual_logs_servers - expected
    result["by_service"]: defaultdict[str, list] = defaultdict(list)
    result["ram_per_server"]: defaultdict[str, int] = defaultdict(int)

    for log in actual:
        result["by_service"][log["service"]].append(log["server"])
        result["ram_per_server"][log["server"]] += log["ram_mb"]

    return result

def main():
    expected = {
        ("srv-1", "auth"),
        ("srv-1", "billing"),
        ("srv-2", "auth"),
        ("srv-2", "notifications")
    }

    actual = [
        {"server": "srv-1", "service": "auth", "ram_mb": 512},
        {"server": "srv-1", "service": "debug-tool", "ram_mb": 128},
        {"server": "srv-2", "service": "auth", "ram_mb": 540},
        {"server": "srv-2", "service": "notifications", "ram_mb": 256}
    ]

    pprint(report(expected, actual), sort_dicts=False)


if __name__ == "__main__":
    main()