"""
Test `language objc class-table dump`.
"""

import lldb
from lldbsuite.test.decorators import *
from lldbsuite.test.lldbtest import *
from lldbsuite.test import lldbutil


class TestCase(TestBase):
    def test(self):
        self.build()
        lldbutil.run_to_source_breakpoint(self, "break here", lldb.SBFileSpec("main.m"))
        self.expect(
            "language objc class-table dump -v ^Counter$",
            substrs=[
                "name = Counter",
                "superclass = NSObject",
                "ivar name = _count",
                "instance method name = count",
            ],
        )
