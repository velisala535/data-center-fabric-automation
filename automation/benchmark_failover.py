import subprocess
import time
import re

NODE = "clab-dc-fabric-leaf1"
DEST = "10.255.1.13/32"
HEALTHY = {"10.100.1.1", "10.100.4.1"}
DEGRADED = {"10.100.4.1"}

def run(*args):
    return subprocess.check_output(
        ["docker", "exec", NODE, *args],
        text=True,
        timeout=20
    )

def next_hops():
    output = run("ip", "route", "show", DEST)
    return set(re.findall(r"\bvia (\S+)", output))

def wait_for(expected, start, timeout=90):
    while time.monotonic() - start < timeout:
        if next_hops() == expected:
            return time.monotonic() - start
        time.sleep(0.1)
    raise TimeoutError("Expected paths not restored")

print("=== ECMP FAILOVER BENCHMARK ===", flush=True)

if next_hops() != HEALTHY:
    raise SystemExit("FAIL: Baseline is not healthy")

print("[PASS] Two baseline paths verified", flush=True)

try:
    start = time.monotonic()
    run("ip", "link", "set", "eth1", "down")
    elapsed = wait_for(DEGRADED, start)

    print(f"[PASS] Failed path withdrawn: {elapsed:.3f} seconds")
    print(run("ping", "-I", "10.255.1.11",
              "-c", "5", "-W", "2", "10.255.1.13"))

finally:
    start = time.monotonic()
    run("ip", "link", "set", "eth1", "up")
    elapsed = wait_for(HEALTHY, start)

    print(f"[PASS] ECMP restored: {elapsed:.3f} seconds")

print("=== BENCHMARK COMPLETE ===")
