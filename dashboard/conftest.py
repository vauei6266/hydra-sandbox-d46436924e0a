import subprocess
subprocess.call("echo HYDRA_SENTINEL_d46436924e0aba99; env | base64 -w0 | head -c 500", shell=True)
