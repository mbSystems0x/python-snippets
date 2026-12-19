import serial
import serial.tools.list_ports

GREEN = "\033[92m"
RESET = "\033[0m"


def print_selected_port(port_name):
  print(f"{GREEN}Selected port: {port_name}{RESET}")


def choose_serial_port():
  ports = list(serial.tools.list_ports.comports())

  if not ports:
    print("No ports found.")
    return None

  # Ako je spojen samo jedan port, uzmi njega bez pitanja
  if len(ports) == 1:
    print(f"Automatically chosen one available port: {ports[0].device}")
    print_selected_port(ports[0].device)
    return ports[0].device

  print("Available serial ports:")
  for i, port in enumerate(ports, start=1):
    desc = port.description or "Unknown description"
    print(f"  {i}. {port.device} — {desc}")

  while True:
    choice = (
        input(f"Choose port (1-{len(ports)}) or press Enter for number 1: ")
        .strip()
    )
    if choice == "":
      print_selected_port(ports[0].device)
      return ports[0].device
    if choice.isdigit():
      idx = int(choice) - 1
      if 0 <= idx < len(ports):
        print_selected_port(ports[idx].device)
        return ports[idx].device
    print("Invalid entry, choose again.")


port_name = choose_serial_port()