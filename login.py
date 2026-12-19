print("Welcome to the Login Script!", '\n')
correct_username = "admin"
correct_password = "admin123"

def count_failure(filename):
    count = {}
    with open(filename) as f:
        for line in f:
            parts = line.split()
            if not parts or not parts[0].startswith("FAILED"):
                continue

            ip = next(
                (part.partition("=")[2] for part in parts if part.startswith("IP=")),
                None,
            )
            if ip:
                count[ip] = count.get(ip, 0) + 1
    return count

while True:
    attempt_username = input("Enter the username: ")
    attempt_password = input("Enter the password: ")
    ip_address = str(input("IP address: "))

    results = count_failure("attempts.log")
    if ip_address in results and results[ip_address] >= 3:
        print("FLAGGED:", ip_address, " is blocked.")

    if attempt_username == correct_username and attempt_password == correct_password:
        attempt = "SUCCESS: "
        print("Access Granted, Logged in","\n")

    else:
        attempt = "FAILED: "
        print("Access Denied, Login Failed", "\n")

    with open("attempts.log", "a") as f:
        f.write(attempt + "username=" + attempt_username + " password=" + attempt_password + " IP=" + ip_address + "\n")