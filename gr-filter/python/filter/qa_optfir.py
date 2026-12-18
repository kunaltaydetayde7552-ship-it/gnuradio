#!/usr/bin/env python
#
# Copyright 2026 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from gnuradio import gr_unittest, filter


class test_optfir(gr_unittest.TestCase):

    def test_high_pass_rejects_zero_width_stopband(self):
        with self.assertRaisesRegex(ValueError, "positive stop band width"):
            filter.optfir.high_pass(1.0, 48000, 0, 4000, 0.1, 60)

    def test_high_pass_accepts_nonzero_stopband(self):
        taps = filter.optfir.high_pass(1.0, 48000, 500, 4000, 0.1, 60)
        self.assertGreater(len(taps), 0)


if __name__ == '__main__':
    gr_unittest.run(test_optfir)
