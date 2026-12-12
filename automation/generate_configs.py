from pathlib import Path

CONFIG_DIR = Path("configs")
CONFIG_DIR.mkdir(exist_ok=True)

devices = {}

for s in range(1, 3):
    devices[f"spine{s}"] = {
        "asn": 65000,
        "loopback": f"10.255.1.{s}",
        "interfaces": [],
        "neighbors": []
    }

for l in range(1, 4):
    devices[f"leaf{l}"] = {
        "asn": 65100 + l,
        "loopback": f"10.255.1.{10+l}",
        "interfaces": [],
        "neighbors": []
    }

for s in range(1, 3):
    for l in range(1, 4):
        subnet = (s - 1) * 3 + l
        spine_ip = f"10.100.{subnet}.1"
        leaf_ip = f"10.100.{subnet}.2"

        spine = devices[f"spine{s}"]
        leaf = devices[f"leaf{l}"]

        spine["interfaces"].append(
            (f"eth{l}", spine_ip)
        )
        leaf["interfaces"].append(
            (f"eth{s}", leaf_ip)
        )

        spine["neighbors"].append(
            (leaf_ip, leaf["asn"])
        )
        leaf["neighbors"].append(
            (spine_ip, spine["asn"])
        )

for l in range(1, 4):
    devices[f"leaf{l}"]["interfaces"].append(
        ("eth3", f"192.168.{l}.1")
    )

for name, device in devices.items():
    lines = [
        "frr defaults traditional",
        f"hostname {name}",
        "service integrated-vtysh-config",
        "!",
        "ip forwarding",
        "!",
        "interface lo",
        f" ip address {device['loopback']}/32",
        "!"
    ]

    for interface, address in device["interfaces"]:
        lines.extend([
            f"interface {interface}",
            f" ip address {address}/{24 if address.startswith('192.168.') else 30}",
            " no shutdown",
            "!"
        ])

    lines.extend([
        "ip prefix-list FABRIC seq 10 permit 10.255.1.0/24 ge 32",
        "!",
        "ip prefix-list FABRIC seq 20 permit 192.168.1.0/24",
        "ip prefix-list FABRIC seq 30 permit 192.168.2.0/24",
        "ip prefix-list FABRIC seq 40 permit 192.168.3.0/24",
        "!",
        "route-map FABRIC permit 10",
        " match ip address prefix-list FABRIC",
        "!",
        f"router bgp {device['asn']}",
        f" bgp router-id {device['loopback']}"
    ])

    for peer, asn in device["neighbors"]:
        lines.append(
            f" neighbor {peer} remote-as {asn}"
        )

    lines.extend([
        " !",
        " address-family ipv4 unicast",
        f"  network {device['loopback']}/32",
        "  maximum-paths 2"
    ])

    if name.startswith("leaf"):
        l = int(name[-1])
        lines.append(f"  network 192.168.{l}.0/24")

    for peer, _ in device["neighbors"]:
        lines.extend([
            f"  neighbor {peer} activate",
            f"  neighbor {peer} route-map FABRIC in",
            f"  neighbor {peer} route-map FABRIC out"
        ])

    lines.extend([
        " exit-address-family",
        "!",
        "end"
    ])

    path = CONFIG_DIR / f"{name}.conf"
    path.write_text("\n".join(lines) + "\n")

    print(f"[OK] Generated {path}")

print("\nConfiguration generation: COMPLETE")
