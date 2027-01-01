seq = 42
command = "LOCK"

request = f"{seq}|{command}|"
response = f"ACK:{seq}"
print("Sent:", request)
print("Received:", response)

if response == f"ACK:{seq}":
    print("Command accepted")
else:
    print("Invalid response")