"""Check the same descriptor we read; preflight never needs the token itself."""

import os
import stat
import sys


def main(path, read=False):
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as file:
            info = os.fstat(file.fileno())
            if (not stat.S_ISREG(info.st_mode) or stat.S_IMODE(info.st_mode) != 0o600
                    or info.st_uid != os.getuid()):
                return 1
            if read:
                sys.stdout.buffer.write(file.read().rstrip(b'\r\n'))
    except OSError:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2:] == ['--read']))
