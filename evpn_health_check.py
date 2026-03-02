from netmiko import ConnectHandler
import re
from tabulate import tabulate
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Full inventory
inventory = {
    "devices": [
        # DC1 Spines
        {"name": "DC1_SPINE1", "host": "172.100.100.11", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC1_SPINE2", "host": "172.100.100.12", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # DC1 Leaves
        {"name": "DC1_LEAF1A", "host": "172.100.100.101", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC1_LEAF1B", "host": "172.100.100.102", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC1_LEAF2A", "host": "172.100.100.103", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC1_LEAF2B", "host": "172.100.100.104", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # DC1 Border
        {"name": "DC1_BORDER_LEAF1", "host": "172.100.100.13", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC1_BORDER_LEAF2", "host": "172.100.100.14", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # DC2 Spines
        {"name": "DC2_SPINE1", "host": "172.100.100.21", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC2_SPINE2", "host": "172.100.100.22", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # DC2 Leaves
        {"name": "DC2_LEAF1A", "host": "172.100.100.121", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC2_LEAF1B", "host": "172.100.100.122", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC2_LEAF2A", "host": "172.100.100.123", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC2_LEAF2B", "host": "172.100.100.124", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # DC2 Border
        {"name": "DC2_BORDER_LEAF1", "host": "172.100.100.23", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        {"name": "DC2_BORDER_LEAF2", "host": "172.100.100.24", "device_type": "arista_eos", "username": "admin", "password": "admin"},
        # WAN Router
        {"name": "WAN", "host": "172.100.100.30", "device_type": "arista_eos", "username": "admin", "password": "admin"},
    ]
}

def parse_bgp_summary(output):
    peers = []
    lines = output.splitlines()
    for line in lines:
        if re.match(r"^Neighbor\s+AS", line):
            continue
        match = re.match(r"(\S+)\s+(\d+)\s+(\S+)\s+\S+\s+\S+\s+\S+\s+\S+\s+\S+", line)
        if match:
            peer_ip, peer_as, state = match.groups()
            peers.append({"neighbor": peer_ip, "as": peer_as, "state": state})
    return peers

def parse_vxlan_interfaces(output):
    """
    Parse all VXLAN interfaces. Returns list of tuples: (vxlan_name, status)
    """
    interfaces = []
    lines = output.splitlines()
    for line in lines:
        m = re.match(r"^(VXLAN\d+).*is (up|down)", line, re.IGNORECASE)
        if m:
            interfaces.append((m.group(1), m.group(2).upper()))
    return interfaces

# Store summary
fabric_summary = []

print("\n===== EVPN FABRIC HEALTH CHECK =====\n")

for device in inventory["devices"]:
    device_name = device["name"]
    host = device["host"]
    print(f"Connecting to {device_name} ({host})...")

    try:
        conn = ConnectHandler(
            device_type=device["device_type"],
            host=host,
            username=device["username"],
            password=device["password"]
        )

        # BGP check
        bgp_output = conn.send_command("show bgp summary")
        peers = parse_bgp_summary(bgp_output)
        down_peers = [p for p in peers if p["state"].lower() != "established"]
        bgp_status = (Fore.GREEN + "✅ All Established" if not down_peers 
                      else Fore.RED + f"❌ {len(down_peers)} Down")

        # VXLAN check
        vxlan_output = conn.send_command("show interfaces | include VXLAN")
        vxlan_interfaces = parse_vxlan_interfaces(vxlan_output)
        if vxlan_interfaces:
            vxlan_status_str = ", ".join(
                [f"{vxlan} {'✅' if status=='UP' else Fore.RED+'❌'}" 
                 for vxlan, status in vxlan_interfaces]
            )
        else:
            vxlan_status_str = Fore.YELLOW + "No VXLAN Interfaces"

        fabric_summary.append([device_name, host, bgp_status, vxlan_status_str])
        conn.disconnect()
    except Exception as e:
        fabric_summary.append([device_name, host, Fore.RED + f"❌ Connection Failed: {e}", Fore.RED + "❌ N/A"])

# Display the table
print("\n===== FABRIC SUMMARY =====")
print(tabulate(fabric_summary, headers=["Device", "IP", "BGP Status", "VXLAN Status"], tablefmt="grid"))
