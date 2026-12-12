import argparse
import json
from pathlib import Path

def validate(directory):
    results = []

    def check(name, passed):
        results.append(bool(passed))
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")

    def load(node, category):
        path = directory / f"{node}-{category}.json"
        return json.loads(path.read_text())

    # Validate all 12 directional BGP neighbor states.
    for spine in range(1, 3):
        node = f"spine{spine}"
        peers = load(node, "bgp").get(
            "ipv4Unicast", {}
        ).get("peers", {})

        for leaf in range(1, 4):
            subnet = (spine - 1) * 3 + leaf
            ip = f"10.100.{subnet}.2"
            peer = peers.get(ip, {})

            check(
                f"{node} BGP neighbor {ip}",
                peer.get("state") == "Established"
                and peer.get("remoteAs") == 65100 + leaf
            )

    for leaf in range(1, 4):
        node = f"leaf{leaf}"
        peers = load(node, "bgp").get(
            "ipv4Unicast", {}
        ).get("peers", {})

        for spine in range(1, 3):
            subnet = (spine - 1) * 3 + leaf
            ip = f"10.100.{subnet}.1"
            peer = peers.get(ip, {})

            check(
                f"{node} BGP neighbor {ip}",
                peer.get("state") == "Established"
                and peer.get("remoteAs") == 65000
            )

    # Validate six remote server routes and ECMP paths.
    for leaf in range(1, 4):
        node = f"leaf{leaf}"
        routes = load(node, "routes")

        expected = {
            (f"10.100.{leaf}.1", "eth1", 1),
            (f"10.100.{leaf+3}.1", "eth2", 1)
        }

        for remote in range(1, 4):
            if remote == leaf:
                continue

            prefix = f"192.168.{remote}.0/24"

            entries = [
                route for route in routes.get(prefix, [])
                if route.get("protocol") == "bgp"
            ]

            installed = [
                hop
                for route in entries
                for hop in route.get("nexthops", [])
                if hop.get("fib") is True
                and hop.get("active") is True
            ]

            check(
                f"{node} installed route {prefix}",
                bool(installed)
            )

            actual = {
                (
                    hop.get("ip"),
                    hop.get("interfaceName"),
                    hop.get("weight")
                )
                for hop in installed
            }

            check(
                f"{node} ECMP redundancy {prefix}",
                actual == expected and len(installed) == 2
            )

    passed = sum(results)
    total = len(results)

    print("\n=== FABRIC VALIDATION SUMMARY ===")
    print(f"Total checks: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total-passed}")
    print(f"Success rate: {passed/total*100:.2f}%")
    print("Overall:", "PASS" if all(results) else "FAIL")

    return 0 if all(results) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    raise SystemExit(validate(args.directory))
