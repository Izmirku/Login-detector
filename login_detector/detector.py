
def get_ip(words):

    before = words.index("from")
    ip = words[before+1]
    return ip


count = 0
limit = 5
failures = {}

    
    
with open("sample_auth.log") as file:
    for line in file:
        if "Failed password" in line:
            
            ip = get_ip(line.split())
            count += 1
            failures[ip]=failures.get(ip,0)+1
            
        elif "Accepted password" in line:
            ip = get_ip(line.split())
            if failures.get(ip,0) >= limit:
                print(f"ALERT ALERT this {ip} may have guessed the password")
            

    

print(f"Total failed logins: {count}")
print(f"Failures per IP: {failures}")
for ip,value in failures.items():
    if value >= limit:
        print(f"{ip} had {value } failed logins")
