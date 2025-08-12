import socket
from datetime import datetime
from colorama import Fore, Style, init

# Colorama başlat
init()

# Kullanıcıdan hedef IP listesi ve port aralığı al
targets_input = input("Hedef IP Adresleri (virgülle ayırın): ")
targets = [ip.strip() for ip in targets_input.split(",")]
start_port = int(input("Başlangıç Portu: "))
end_port = int(input("Bitiş Portu: "))

for target in targets:
    filename = f"scan_results_{target.replace('.', '_')}.txt"

    with open(filename, "w") as file:
        file.write(f"Hedef: {target}\n")
        file.write(f"Tarama Başladı: {datetime.now()}\n\n")

        print(f"\n{Fore.CYAN}Hedef: {target}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Tarama Başladı: {datetime.now()}{Style.RESET_ALL}\n")

        for port in range(start_port, end_port + 1):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            socket.setdefaulttimeout(0.5)
            result = sock.connect_ex((target, port))
            if result == 0:
                try:
                    service_name = socket.getservbyport(port)
                except:
                    service_name = "Bilinmeyen Servis"
                line = f"[+] Açık Port: {port} ({service_name})"
                print(Fore.GREEN + line + Style.RESET_ALL)
                file.write(line + "\n")
            else:
                line = f"[-] Kapalı Port: {port}"
                print(Fore.RED + line + Style.RESET_ALL)
            sock.close()

        file.write(f"\nTarama Bitti: {datetime.now()}\n")

    print(f"\n{Fore.YELLOW}Tarama tamamlandı. Sonuçlar '{filename}' dosyasına kaydedildi.{Style.RESET_ALL}")
