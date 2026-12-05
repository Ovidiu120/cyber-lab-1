import csv
import ipaddress
import sys

INDICATORS = {ipaddress.ip_address("192.0.2.10")}

def scan(path):
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            for field in ("src_ip", "dst_ip"):
                try:
                    address = ipaddress.ip_address(row.get(field, ""))
                except ValueError:
                    continue
                if address in INDICATORS:
                    yield field, str(address)

if __name__ == "__main__":
    for field, address in scan(sys.argv[1]):
        print(f"MATCH {field}: {address}")
