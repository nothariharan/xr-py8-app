import r8kit
from r8kit import omega_one
from r8kit import sigma_one
from r8kit.direct import direct_one


def call_omega(s):
    return omega_one(s)


def call_sigma(s):
    return sigma_one(s)


def call_direct(s):
    return direct_one(s)


def call_attr(s):
    return r8kit.omega_one(s)


def local_plain(s):
    return call_direct(s)
