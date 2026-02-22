from scanner import scan_ports
from report import generate_report


def main():
    print("=== NetSecureScan ===")

    target = input("Enter Target IP or Domain: ")
    start_port = int(input("Enter Start Port: "))
    end_port = int(input("Enter End Port: "))

    open_ports = scan_ports(target, start_port, end_port)
    generate_report(target, open_ports)


if __name__ == "__main__":
    main()