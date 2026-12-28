import datetime
import argparse
import sys

def get_ip(words):

    
    ip = words[-4]
    return ip
def get_time(word):
    timestamp = word[0] + " " + word[1] + " " + word[2] +  " 2026"

    time = datetime.datetime.strptime(
    timestamp, "%b %d %H:%M:%S %Y"
    )
    return time


def is_attack(times):
    for i in range(len(times) - (limit - 1)):
        if times[i + limit - 1] - times[i] <= window:
            return True
    return False



parser = argparse.ArgumentParser()
parser.add_argument('filename')
args = parser.parse_args()



count = 0
limit = 5
failures = {}
window = datetime.timedelta(seconds=60)

try :
    with open(args.filename) as file:
    
        for line in file:
            
            if "Failed password" in line:
                
                ip = get_ip(line.split())
                time =get_time(line.split())
                
            
                count += 1
                failures.setdefault(ip, []).append(time)

                
                
            elif "Accepted password" in line:
                ip = get_ip(line.split())
                if is_attack(failures.get(ip, [])):
                    print(f"ALERT ALERT this {ip} may have guessed the password")
except FileNotFoundError:
    sys.exit("Give a filename of an existing file")

print(f"Total failed logins: {count}")


for ip,value in failures.items():
    print(f"IP : {ip} , Count {len(value)}" )
    print(f"First failure : {value[0]}\n")
    print(f"Last failure : {value[-1]}\n")
for ip,value in failures.items():
    if is_attack(value):
        print(f"{ip} had more or equal to {limit} failures in a minute, TOTAL {len(value)} failed logins")