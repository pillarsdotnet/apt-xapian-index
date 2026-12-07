# -*- coding: utf-8 -*-
from __future__ import annotations

import functools
import os.path
import unittest

import apt

import axi
import axi.indexer


@functools.lru_cache(maxsize=1)
def _candidate_names() -> tuple[str, ...]:
    """The first few package names that really are in this apt cache.

    THESE USED TO BE WRITTEN DOWN as ["apt", "libept-dev", "gedit"], and
    libept left Debian long ago, so every test that indexed that list has been
    failing with

        KeyError: "The cache has no package named 'libept-dev'"

    for as long as that was true. Nothing in these tests depends on WHICH
    packages are indexed - only that the names resolve to real ones - so they
    are read out of the cache rather than hardcoded, which is also why no
    assertion below mentions a package by name.
    """
    cache = apt.Cache()
    names: list[str] = []
    for pkg in cache:
        if pkg.candidate is None:
            continue
        names.append(pkg.name)
        if len(names) == 4:
            break
    return tuple(names)


def pkgnames(count: int = 3, offset: int = 0) -> list[str]:
    """`count` real package names, skipping the first `offset` of them."""
    names = _candidate_names()
    if len(names) < count + offset:
        raise unittest.SkipTest(
            "this apt cache offers %d installable packages; the test needs %d."
            " Run apt-get update." % (len(names), count + offset))
    return list(names[offset:offset + count])


class AxiTestBase(unittest.TestCase):
    def assertCleanIndex(self) -> None:
        self.assertTrue(os.path.exists(axi.XAPIANINDEX))
        self.assertTrue(os.path.exists(axi.XAPIANDBSTAMP))
        self.assertTrue(os.path.exists(axi.XAPIANDBVALUES))
        self.assertTrue(os.path.exists(axi.XAPIANDBDOC))
        self.assertTrue(not os.path.exists(axi.XAPIANDBUPDATESOCK))
        indexer: axi.indexer.Indexer | None

        # Index is clean and up to date: an indexer should tell us that it does
        # not need to run
        progress = axi.indexer.SilentProgress()
        indexer = axi.indexer.Indexer(progress, True)
        self.assertTrue(indexer.lock())
        self.assertTrue(not indexer.setupIndexing())
        indexer = None
