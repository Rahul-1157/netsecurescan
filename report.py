from datetime import datetime


def generate_report(target, open_ports):
    filename = f"scan_report_{target}.txt"

    with open(filename, "w") as file:
        file.write("NetSecureScan Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Target: {target}\n")
        file.write(f"Scan Time: {datetime.now()}\n\n")

        if not open_ports:
            file.write("No open ports found.\n")
        else:
            for port, service in open_ports:
                file.write(f"Port {port} | Service: {service}\n")

    print(f"\nReport saved as {filename}")