# -*- coding: utf-8 -*-
# This file is load-bearing, and it is worth saying why, because it is empty.
#
# It makes "test" a REGULAR package rather than a namespace one. Python's
# import system prefers a regular package found anywhere on sys.path to a
# namespace portion in the current directory, and libpython3.14-stdlib ships
# /usr/lib/python3.14/test with an __init__.py of its own - measured on both
# Debian sid and Ubuntu 26.10. So without this file, "python3 -m nose2 test"
# imported CPython's own test suite and ran that: 70 tests, 12 failures and 4
# errors, none of them from this package, in a build whose only report was
# that the tests had failed.
#
# Making it a package also means test_indexer.py imports its helpers as
# "from . import tools" - "import tools" worked only while nose2 was putting
# this directory on sys.path for a namespace discovery.
