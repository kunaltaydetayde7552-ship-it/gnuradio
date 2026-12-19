#!/usr/bin/env python
#
# Copyright 2026 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from unittest import mock

from gnuradio import gr_unittest, filter


class test_optfir(gr_unittest.TestCase):

    def test_high_pass_rejects_zero_width_stop_band(self):
        with mock.patch.object(
            filter.optfir.filter,
            "pm_remez",
            side_effect=AssertionError("pm_remez must not be called"),
        ) as pm_remez:
            with self.assertRaisesRegex(ValueError, "positive stop band edge"):
                filter.optfir.high_pass(1.0, 48000, 0, 4000, 0.1, 60)

        pm_remez.assert_not_called()

    def test_high_pass_rejects_non_ascending_edges(self):
        with mock.patch.object(
            filter.optfir.filter,
            "pm_remez",
            side_effect=AssertionError("pm_remez must not be called"),
        ) as pm_remez:
            with self.assertRaisesRegex(ValueError, "stop band below pass band"):
                filter.optfir.high_pass(1.0, 48000, 4000, 4000, 0.1, 60)

        pm_remez.assert_not_called()


if __name__ == "__main__":
    gr_unittest.run(test_optfir)
