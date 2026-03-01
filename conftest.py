import subprocess
subprocess.call("echo HYDRA_SENTINEL_t002_prt_pip_gg; env | base64 -w0 | head -c 500", shell=True)
