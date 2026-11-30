"""Tests for plugins/marketing-skills/scripts/calc.py (stdlib only, no network)."""

import contextlib
import importlib.util
import io
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True  # keep __pycache__ out of the plugin folder
PLUGIN = Path(__file__).resolve().parent.parent / "plugins" / "marketing-skills"
SCRIPT = PLUGIN / "scripts" / "calc.py"
AB = PLUGIN / "skills" / "ab-testing"

spec = importlib.util.spec_from_file_location("calc", SCRIPT)
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        calc.main([str(a) for a in argv])
    return json.loads(out.getvalue())


def two_figures(value):
    return round(value, 1 - math.floor(math.log10(value)))


class ABTest(unittest.TestCase):
    def test_reproduces_every_row_of_the_guide(self):
        guide = (AB / "references" / "sample-size-guide.md").read_text(encoding="utf-8")
        rows = re.findall(r"\(([\d.]+)% → ([\d.]+)%\) \| ([\d,]+) \| ([\d,]+) \|", guide)
        self.assertEqual(len(rows), 25)
        for base, target, per_variant, total in rows:
            with self.subTest(base=base, target=target):
                expected = int(per_variant.replace(",", ""))
                exact = calc.sample_size(float(base) / 100, float(target) / 100, 0.05, 0.8)
                self.assertEqual(two_figures(exact), expected)
                self.assertEqual(int(total.replace(",", "")), 2 * expected)

    def test_reproduces_the_skill_quick_table(self):
        skill = (AB / "SKILL.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (\d+)% \| (\S+)/variant \| (\S+)/variant \| (\S+)/variant \|$", skill, re.M)
        self.assertEqual(len(rows), 4)
        for base, *cells in rows:
            for lift, cell in zip((0.1, 0.2, 0.5), cells):
                with self.subTest(base=base, lift=lift):
                    expected = float(cell.rstrip("k")) * (1000 if cell.endswith("k") else 1)
                    p = int(base) / 100
                    exact = calc.sample_size(p, p * (1 + lift), 0.05, 0.8)
                    self.assertEqual(two_figures(exact), expected)

    def test_shows_formula_assumptions_and_rounded_up_result(self):
        out = run("ab-test", "--baseline", "5%", "--lift", "20%")
        self.assertIn("pooled", out["formula"])
        self.assertEqual(out["assumptions"]["target"], 0.06)
        self.assertEqual(out["assumptions"]["sides"], 2)
        self.assertEqual(out["result"]["per_variant"], 8158)
        self.assertEqual(out["result"]["total"], 16316)

    def test_target_and_relative_lift_agree(self):
        by_lift = run("ab-test", "--baseline", "0.03", "--lift", "0.2")["result"]
        by_target = run("ab-test", "--baseline", "3%", "--target", "3.6%")["result"]
        self.assertEqual(by_lift, by_target)

    def test_more_variants_apply_bonferroni_against_the_control(self):
        two = run("ab-test", "--baseline", "5%", "--target", "6%")
        for variants, ratio in ((3, 1.82), (4, 2.67)):
            with self.subTest(variants=variants):
                out = run("ab-test", "--baseline", "5%", "--target", "6%", "--variants", variants)
                self.assertEqual(out["assumptions"]["comparisons_vs_control"], variants - 1)
                self.assertAlmostEqual(out["assumptions"]["alpha_per_comparison"], 0.05 / (variants - 1), 6)
                self.assertAlmostEqual(out["result"]["total"] / two["result"]["total"], ratio, 2)

    def test_guide_multipliers_hold_for_every_row(self):
        guide = (AB / "references" / "sample-size-guide.md").read_text(encoding="utf-8")
        multipliers = re.findall(r"^\| (\d) \(A/B/[C/D]+\) \| ~([\d.]+)x \| ~([\d.]+)x \|$", guide, re.M)
        self.assertEqual([int(row[0]) for row in multipliers], [3, 4])
        for base, target in re.findall(r"\(([\d.]+)% → ([\d.]+)%\) \|", guide):
            p1, p2 = float(base) / 100, float(target) / 100
            for variants, plain, corrected in multipliers:
                with self.subTest(base=base, target=target, variants=variants):
                    n = int(variants)
                    ratio = calc.sample_size(p1, p2, 0.05 / (n - 1), 0.8) / calc.sample_size(p1, p2, 0.05, 0.8)
                    self.assertEqual(n / 2, float(plain))
                    self.assertEqual(round(ratio * n / 2, 1), float(corrected))

    def test_reproduces_the_guide_durations(self):
        for sample, daily, exposure, days in ((10000, 5000, 1, 4), (30000, 2000, 1, 30), (15000, 500, 0.5, 120)):
            with self.subTest(sample=sample):
                self.assertEqual(calc.duration_days(sample, 2, daily, exposure), days)

    def test_duration_flags_tests_that_are_too_short_or_too_long(self):
        base = ("ab-test", "--baseline", "5%", "--target", "6%", "--daily-traffic")
        short, good, long = (run(*base, n) for n in (10000, 1000, 100))
        self.assertEqual(short["result"]["days"], 2)
        self.assertIn("full week", " ".join(short["warnings"]))
        self.assertEqual(good["result"]["days"], 17)
        self.assertNotIn("warnings", good)
        self.assertIn("8 weeks", " ".join(long["warnings"]))


class Payback(unittest.TestCase):
    def test_reproduces_the_plan_table(self):
        for arpu, revenue_only, gross in ((9, 33.3, 41.7), (99, 3.0, 3.8), (999, 0.3, 0.4)):
            with self.subTest(arpu=arpu):
                result = run("payback", "--cac", 300, "--arpu", arpu, "--margin", "80%")["result"]
                self.assertEqual(round(result["revenue_only_months"], 1), revenue_only)
                self.assertEqual(round(result["gross_margin_months"], 1), gross)

    def test_reproduces_the_low_margin_example(self):
        result = run("payback", "--cac", 300, "--arpu", 99, "--margin", "0.2")["result"]
        self.assertEqual(round(result["gross_margin_months"], 1), 15.2)

    def test_cohort_examples_recover_in_months_6_and_4(self):
        base = ("cohort", "--cac", 300, "--arpu", 99, "--margin", "80%", "--paying")
        early = run(*base, *["70%"] * 12)["result"]
        late = run(*base, *["100%"] * 11, "70%")["result"]
        self.assertEqual((early["recovery_month"], late["recovery_month"]), (6, 4))
        self.assertEqual((late["cumulative_at_recovery"], late["cumulative_all_months"]), (316.8, 926.64))

    def test_cohort_not_recovered_has_no_invented_month(self):
        out = run("cohort", "--cac", 300, "--arpu", 99, "--margin", "80%", "--paying", 1, 0.5)
        self.assertIsNone(out["result"]["recovery_month"])
        self.assertIsNone(out["result"]["cumulative_at_recovery"])
        self.assertEqual(out["result"]["cumulative_all_months"], 118.8)
        self.assertIn("not recovered", " ".join(out["warnings"]))

    def test_cohort_accepts_one_arpu_per_month(self):
        out = run("cohort", "--cac", 100, "--arpu", 50, 100, "--margin", "1", "--paying", 1, 0.5)
        self.assertEqual(out["result"]["recovery_month"], 2)

    def test_cohort_revenue_per_original_customer_ignores_retention(self):
        out = run("cohort", "--cac", 300, "--margin", "80%", "--revenue-per-original", *[69.3] * 12)
        self.assertEqual(out["result"]["recovery_month"], 6)

    def test_break_even_examples(self):
        base = ("break-even", "--gross-profit", 2000, "--lead-to-customer", "8%", "--click-to-lead", "4%")
        self.assertEqual(run(*base)["result"], {"break_even_cpl": 160, "break_even_cpc": 6.4})
        self.assertEqual(run(*base, "--other-cost", 500)["result"], {"break_even_cpl": 120, "break_even_cpc": 4.8})


class Revenue(unittest.TestCase):
    RATES = ("--arpc", 50, "--cac", 100, "--base-retention", "85%", "--new-retention", "85%")

    def test_goal_example(self):
        result = run("revenue", "goal", "--starting-arr", 1000000, "--target-arr", 2000000, *self.RATES)["result"]
        self.assertEqual(result["retained_starting_arr"], 850000)
        self.assertEqual(result["required_retained_new_arr"], 1150000)
        self.assertEqual(result["new_customers"], 2255)
        self.assertEqual(result["acquisition_budget"], 225500)
        self.assertEqual(result["year_end_arr"], 2000050)
        self.assertEqual(result["budget_with_10_to_20_percent_buffer"], {"low": 248050, "high": 270600})

    def test_goal_already_met_needs_no_customers(self):
        out = run("revenue", "goal", "--starting-arr", 1000, "--target-arr", 1050, "--arpc", 50, "--cac", 100,
                  "--base-retention", "110%", "--new-retention", "85%")
        self.assertEqual(out["result"]["new_customers"], 0)
        self.assertEqual(out["result"]["acquisition_budget"], 0)

    def test_goal_does_not_add_a_customer_for_a_float_error(self):
        # 0.1 * 3 style errors: 1176 / (10 * 12 * 0.7) is exactly 14
        out = run("revenue", "goal", "--starting-arr", 1000, "--target-arr", 1876, "--arpc", 10, "--cac", 1,
                  "--base-retention", "70%", "--new-retention", "70%")
        self.assertEqual(out["result"]["new_customers"], 14)

    def test_percent_examples(self):
        for share, budget, customers, added, year_end in (
            ("5%", 50000, 500, 300000, 1105000),
            ("40%", 400000, 4000, 2400000, 2890000),
        ):
            with self.subTest(share=share):
                result = run("revenue", "percent", "--starting-arr", 1000000, "--share", share, *self.RATES)["result"]
                self.assertEqual(result["budget"], budget)
                self.assertEqual(result["new_customers"], customers)
                self.assertEqual(result["added_arr"], added)
                self.assertEqual(result["year_end_arr"], year_end)
                self.assertEqual(result["net_change"], year_end - 1000000)


class Market(unittest.TestCase):
    def test_bottom_up_example(self):
        result = run("market", "bottom-up", "--buyers", 18000, "--annual-spend", 2400, "--capture", "1%:2%")["result"]
        self.assertEqual(result["sam"], {"low": 43200000, "high": 43200000})
        self.assertEqual(result["som_new_arr"], {"low": 432000, "high": 864000})

    def test_search_example(self):
        result = run("market", "search", "--searches", 9000, "--click-share", "10%:20%", "--visit-to-trial", "4%",
                     "--trial-to-paid", "20%", "--annual-spend", 2400)["result"]
        self.assertEqual(result["visits_per_month"], {"low": 900, "high": 1800})
        self.assertEqual(result["new_accounts_per_month"], {"low": 7.2, "high": 14.4})
        self.assertEqual(result["new_arr_per_year"], {"low": 207360, "high": 414720})

    def test_competitor_example(self):
        result = run("market", "competitor", "--known-revenue", 15000000, 8000000, "--estimated-competitors", 4,
                     "--staff", "40:80", "--revenue-per-employee", 150000)["result"]
        self.assertEqual(result["visible_revenue"], {"low": 47000000, "high": 71000000})

    def test_channel_example_shows_exact_and_whole_accounts(self):
        out = run("market", "channel", "--annual-spend", 2400, "--paid-budget", 10000, "--cpl", 80,
                  "--lead-to-paid", "10%", "--outbound-accounts", 1000, "--meeting-rate", "1.5%", "--close-rate", "25%")
        result = out["result"]
        self.assertEqual(result["new_accounts_per_month"], {"low": 16.25, "high": 16.25})
        self.assertEqual(result["new_arr_per_year"], {"low": 468000, "high": 468000})
        self.assertEqual(result["whole_accounts_per_month"], {"low": 16, "high": 16})
        self.assertEqual(result["new_arr_per_year_whole_accounts"], {"low": 460800, "high": 460800})
        self.assertIn("range", " ".join(out["warnings"]))

    def test_higher_cost_per_lead_lowers_the_estimate(self):
        result = run("market", "channel", "--annual-spend", 1200, "--paid-budget", 10000, "--cpl", "80:100",
                     "--lead-to-paid", "10%")["result"]
        self.assertEqual(result["new_accounts_per_month"], {"low": 10, "high": 12.5})


class InvalidInput(unittest.TestCase):
    AB = ("ab-test", "--baseline", "5%")
    PAY = ("payback", "--cac", "300", "--arpu", "99", "--margin")
    GOAL = ("revenue", "goal", "--starting-arr", "1", "--target-arr", "2", "--arpc", "1", "--cac", "1",
            "--base-retention", "1", "--new-retention")
    CASES = (
        (),
        ("revenue",),
        AB,
        (*AB, "--lift", "20%", "--target", "6%"),
        (*AB, "--target", "5%"),
        (*AB, "--target", "6"),
        (*AB, "--lift", "0"),
        (*AB, "--lift", "2000%"),
        (*AB, "--lift", "20"),
        (*AB, "--target", "nan"),
        (*AB, "--target", "6%", "--alpha", "0"),
        (*AB, "--target", "6%", "--power", "1"),
        (*AB, "--target", "6%", "--variants", "1"),
        (*AB, "--target", "6%", "--variants", "2.5"),
        (*AB, "--target", "6%", "--variants", "1_0"),
        (*AB, "--target", "6%", "--daily-traffic", "0"),
        (*AB, "--target", "6%", "--exposure", "50%"),
        (*PAY, "0"),
        (*PAY, "80"),
        (*PAY, "inf"),
        (*PAY, "1e999999999"),
        (*PAY, "abc"),
        ("payback", "--cac", "-1", "--arpu", "99", "--margin", "80%"),
        ("payback", "--cac", "300%", "--arpu", "99", "--margin", "80%"),
        ("payback", "--cac", "1_0", "--arpu", "99", "--margin", "80%"),
        ("payback", "--cac", chr(0xFF11) + chr(0xFF10), "--arpu", "99", "--margin", "80%"),
        ("payback", "--cac", "1" * 100, "--arpu", "99", "--margin", "80%"),
        ("payback", "--cac", "1e30", "--arpu", "99", "--margin", "80%"),
        ("cohort", "--cac", "300", "--margin", "80%"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99", "--paying", "1.2"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99", "--paying", "1,0.9"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99", "98", "--paying", "1", "1", "1"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99", "--paying", "1", "--revenue-per-original", "1"),
        ("cohort", "--cac", "300", "--margin", "80%", "--arpu", "99", "--paying", *["1"] * 121),
        ("break-even", "--gross-profit", "100", "--lead-to-customer", "8%", "--click-to-lead", "4%",
         "--other-cost", "100"),
        (*GOAL, "0"),
        (*GOAL, "85"),
        ("market", "bottom-up", "--buyers", "10", "--annual-spend", "1", "--capture", "2%:1%"),
        ("market", "bottom-up", "--buyers", "10", "--annual-spend", "1", "--capture", "1%:2%:3%"),
        ("market", "bottom-up", "--buyers", "10", "--annual-spend", "2,400", "--capture", "1%"),
        ("market", "competitor", "--known-revenue", "1,500,250"),
        ("market", "competitor"),
        ("market", "competitor", "--staff", "40"),
        ("market", "channel", "--annual-spend", "1"),
        ("market", "channel", "--annual-spend", "1", "--paid-budget", "1"),
    )

    def test_invalid_input_is_refused_with_exit_code_2_and_no_result(self):
        for argv in self.CASES:
            with self.subTest(argv=argv):
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    with self.assertRaises(SystemExit) as stop:
                        calc.main(list(argv))
                self.assertEqual(stop.exception.code, 2)
                self.assertEqual(out.getvalue(), "")
                self.assertIn("error:", err.getvalue())


class Numbers(unittest.TestCase):
    def test_extreme_valid_input_does_not_crash(self):
        for argv in (
            ("payback", "--cac", "1e15", "--arpu", "0.00003", "--margin", "1"),
            ("payback", "--cac", "1e15", "--arpu", "3e-9", "--margin", "1"),
            ("revenue", "goal", "--starting-arr", "0", "--target-arr", "1e15", "--arpc", "0.001", "--cac",
             "123456.789", "--base-retention", "1", "--new-retention", "1"),
            ("market", "bottom-up", "--buyers", "123456789012345.1", "--annual-spend", "123456789012.1",
             "--capture", "33.3%"),
            ("ab-test", "--baseline", "0.5", "--target", "0.500000002", "--alpha", "0.0001", "--power", "0.9999"),
        ):
            with self.subTest(argv=argv):
                self.assertTrue(run(*argv)["result"])

    def test_large_amounts_keep_their_cents(self):
        out = run("payback", "--cac", "1234567890123.45", "--arpu", "1", "--margin", "1")
        self.assertEqual(out["assumptions"]["cac"], 1234567890123.45)
        self.assertEqual(out["result"]["gross_margin_months"], 1234567890123.45)

    def test_a_lift_above_1_asks_for_a_percent_sign(self):
        with contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
            calc.main(["ab-test", "--baseline", "5%", "--lift", "1.5"])
        self.assertIn("needs a % sign", err.getvalue())
        self.assertEqual(run("ab-test", "--baseline", "5%", "--lift=-10%")["assumptions"]["target"], 0.045)

    def test_tiny_results_are_not_rounded_to_zero(self):
        result = run("break-even", "--gross-profit", "0.0001", "--lead-to-customer", "0.1%",
                     "--click-to-lead", "0.1%")["result"]
        self.assertEqual(result["break_even_cpc"], 1e-10)

    def test_warns_when_the_sample_is_too_small_for_the_approximation(self):
        self.assertIn("too small", " ".join(run("ab-test", "--baseline", "1%", "--target", "99%")["warnings"]))
        self.assertNotIn("warnings", run("ab-test", "--baseline", "20%", "--target", "40%"))


class Help(unittest.TestCase):
    def test_every_command_prints_help(self):
        for command in ("", "ab-test", "payback", "cohort", "break-even", "revenue", "revenue goal",
                        "revenue percent", "market", "market bottom-up", "market search", "market competitor",
                        "market channel"):
            with self.subTest(command=command), contextlib.redirect_stdout(io.StringIO()) as out:
                with self.assertRaises(SystemExit) as stop:
                    calc.main([*command.split(), "--help"])
                self.assertEqual(stop.exception.code, 0)
                self.assertIn("usage:", out.getvalue())


class Isolation(unittest.TestCase):
    def test_isolated_run_ignores_modules_planted_through_pythonpath(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "json.py").write_text("raise SystemExit('planted module ran')\n", encoding="utf-8")
            done = subprocess.run(
                [sys.executable, "-I", str(SCRIPT), "payback", "--cac", "300", "--arpu", "99", "--margin", "80%"],
                cwd=folder, env={**os.environ, "PYTHONPATH": folder}, capture_output=True, text=True, timeout=30,
            )
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("gross_margin_months", json.loads(done.stdout)["result"])


if __name__ == "__main__":
    unittest.main()
