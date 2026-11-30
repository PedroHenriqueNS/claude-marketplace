#!/usr/bin/env python3
"""Marketing calculators: no network, no keys, no files written. Python 3.9+, stdlib only.

Run as `python3 -I calc.py <command> --help`. Output is JSON: formula, assumptions, result.
The formulas are the ones in the marketing-skills references; tests/ checks them against those files.
"""

import argparse
import json
import math
import re
from decimal import ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP, Decimal, InvalidOperation
from statistics import NormalDist

MAX_VALUE = Decimal("1e15")
MIN_POSITIVE = Decimal("1e-9")
MAX_MONTHS = 120


# --- input -------------------------------------------------------------------

def decimal(text, low, high, percent_ok, bare_high):
    """Parse a plain ASCII number, or a percentage ("5%") where allowed, and check its range."""
    text = text.strip()
    percent = percent_ok and text.endswith("%")
    digits = text[:-1] if percent else text
    # A comma is never accepted: "2,400" could mean 2400 or two numbers.
    if len(digits) > 40 or not re.fullmatch(r"[+-]?([0-9]+\.?[0-9]*|\.[0-9]+)([eE][+-]?[0-9]+)?", digits):
        raise argparse.ArgumentTypeError("not a plain number (no commas or currency"
                                         + (")" if percent_ok else "; % only for rates)"))
    try:
        value = Decimal(digits)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("exponent too large") from None
    # Compare before any arithmetic (abs() included): "1e999999999" overflows in it.
    if not -MAX_VALUE <= value <= MAX_VALUE:
        raise argparse.ArgumentTypeError("must be a number up to 1e15")
    if percent:
        value /= 100
    if not percent and bare_high < value <= high:
        raise argparse.ArgumentTypeError("a value above 1 needs a % sign: 20% or 0.2, not 20")
    if not low <= value <= high:
        hint = ' (write rates as 0.05 or "5%")' if percent_ok else ""
        raise argparse.ArgumentTypeError(f"must be between {low} and {high}{hint}")
    return value


def number(low, high, percent_ok=False, bare_high=MAX_VALUE):
    return lambda text: decimal(text, Decimal(low), Decimal(high), percent_ok, bare_high)


positive = number(MIN_POSITIVE, MAX_VALUE)
non_negative = number(0, MAX_VALUE)
rate = number(MIN_POSITIVE, 1, True)             # 0 < rate <= 100%
open_rate = number("1e-9", "0.999999999", True)  # strictly between 0 and 100%
share = number(0, 1, True)
lift = number(-1, 1000, True, bare_high=1)       # "20" would mean 2000%: above 1 it needs the %
base_retention = number(0, 3, True)              # net revenue retention can pass 100%
new_retention = number(MIN_POSITIVE, 3, True)


def variants(text):
    if not re.fullmatch("[2-9]|10", text):
        raise argparse.ArgumentTypeError("must be a whole number from 2 to 10")
    return int(text)


def span(item):
    """"40:80" is a low:high range; a single value is a range of one point."""
    def parse(text):
        values = [item(part) for part in text.split(":", 2)]
        if len(values) > 2 or values[0] > values[-1]:
            raise argparse.ArgumentTypeError("use VALUE or LOW:HIGH")
        return values[0], values[-1]
    return parse


# --- output ------------------------------------------------------------------

def plain(value):
    """Decimals as JSON numbers; (low, high) tuples as objects."""
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(f"{float(value):.15g}")
    if isinstance(value, tuple):
        return {"low": plain(value[0]), "high": plain(value[1])}
    if isinstance(value, (list, dict)):
        return [plain(v) for v in value] if isinstance(value, list) else {k: plain(v) for k, v in value.items()}
    return value


def report(formula, assumptions, result, warnings=()):
    out = {"formula": formula, "assumptions": assumptions, "result": result}
    if warnings:
        out["warnings"] = list(warnings)
    print(json.dumps(plain(out), indent=1))


def given(args, *names):
    return {name: getattr(args, name) for name in names if getattr(args, name) is not None}


# --- A/B test (ab-testing/references/sample-size-guide.md) --------------------

def sample_size(p1, p2, alpha, power):
    """Unrounded sample per variant: two-sided two-proportion z-test, pooled variance under the null."""
    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_power = NormalDist().inv_cdf(power)
    mean = (p1 + p2) / 2
    null = z_alpha * math.sqrt(2 * mean * (1 - mean))
    alternative = z_power * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return ((null + alternative) / (p2 - p1)) ** 2


def duration_days(per_variant, variants, daily_traffic, exposure):
    return math.ceil(Decimal(per_variant * variants) / (Decimal(daily_traffic) * Decimal(exposure)))


def ab_test(args, parser):
    target = args.target if args.target is not None else args.baseline * (1 + args.lift)
    if not 0 < target < 1:
        parser.error("the lift takes the target rate outside 0-100%")
    if abs(target - args.baseline) < MIN_POSITIVE:
        parser.error("the target must differ from the baseline")
    if args.exposure is not None and args.daily_traffic is None:
        parser.error("--exposure needs --daily-traffic")
    comparisons = args.variants - 1
    alpha = args.alpha / comparisons
    exact = sample_size(float(args.baseline), float(target), float(alpha), float(args.power))
    per_variant = math.ceil(exact)
    assumptions = {
        "baseline": args.baseline, "target": target, "relative_lift": target / args.baseline - 1,
        "alpha": args.alpha, "sides": 2, "power": args.power, "variants": args.variants,
        "comparisons_vs_control": comparisons, "alpha_per_comparison": alpha,
        "design": "equal allocation, fixed sample decided in advance, normal approximation"
                  + ("" if comparisons == 1 else ", Bonferroni across comparisons with the control"),
    }
    result = {"per_variant": per_variant, "total": per_variant * args.variants}
    warnings = []
    if per_variant * min(args.baseline, 1 - args.baseline, target, 1 - target) < 10:
        warnings.append("Fewer than 10 expected conversions (or non-conversions) per variant: the sample is too "
                        "small for this approximation. Use an exact method.")
    if args.variants >= 5:
        warnings.append("5 or more variants: consider testing fewer.")
    if args.daily_traffic is not None:
        exposure = args.exposure or Decimal(1)
        assumptions.update(daily_eligible_visitors=args.daily_traffic, exposure=exposure)
        days = result["days"] = duration_days(per_variant, args.variants, args.daily_traffic, exposure)
        if days < 7:
            warnings.append("Sample reached in under 7 days: still run at least 1 full week "
                            "(2 business cycles for B2B).")
        elif days > 56:
            warnings.append("Longer than 8 weeks: see 'When Sample Size Requirements Are Too High' in the guide.")
    report("pooled two-proportion z-test: n = ((z[1-alpha/2]*sqrt(2*p*(1-p)) + z[power]*sqrt(p1*(1-p1)+p2*(1-p2)))"
           " / (p2-p1))^2, p = (p1+p2)/2, rounded up; alpha is divided by the comparisons with the control; "
           "days = total / (daily visitors * exposure), rounded up", assumptions, result, warnings)


# --- Ad payback (ads/references/payback-period.md) -----------------------------

def payback(args, parser):
    report("gross-margin payback (months) = CAC / (monthly ARPU * gross margin)",
           {**given(args, "cac", "arpu", "margin"), "model": "steady revenue, no churn, no payment delay"},
           {"gross_margin_months": args.cac / (args.arpu * args.margin), "revenue_only_months": args.cac / args.arpu})


def cohort(args, parser):
    if args.revenue_per_original is not None:
        if args.arpu is not None or args.paying is not None:
            parser.error("--revenue-per-original already includes retention: don't add --arpu or --paying")
        revenue = args.revenue_per_original
    else:
        if args.arpu is None or args.paying is None:
            parser.error("give --arpu and --paying, or --revenue-per-original")
        arpu = args.arpu * len(args.paying) if len(args.arpu) == 1 else args.arpu
        if len(arpu) != len(args.paying):
            parser.error("--arpu needs one value, or one per month in --paying")
        revenue = [a * p for a, p in zip(arpu, args.paying)]
    if len(revenue) > MAX_MONTHS:
        parser.error(f"at most {MAX_MONTHS} months")
    total, month, at_recovery = Decimal(0), None, None
    for n, value in enumerate(revenue, 1):
        total += value * args.margin
        if month is None and total >= args.cac:
            month, at_recovery = n, total
    warnings = [] if month else ["CAC not recovered in the months given. Don't extrapolate a date."]
    report("first month n where sum(months 1..n: ARPU * gross margin * share of original customers still paying)"
           " >= CAC; revenue per original customer already includes that share",
           given(args, "cac", "margin", "arpu", "paying", "revenue_per_original"),
           {"recovery_month": month, "cumulative_at_recovery": at_recovery,
            "months_given": len(revenue), "cumulative_all_months": total}, warnings)


def break_even(args, parser):
    profit = args.gross_profit - args.other_cost
    if profit <= 0:
        parser.error("--other-cost uses up all the gross profit, so there is no break-even cost")
    cpl = profit * args.lead_to_customer
    report("break-even CPL = (gross profit per new customer - other acquisition costs) * lead-to-customer rate; "
           "break-even CPC = break-even CPL * click-to-lead rate",
           {**given(args, "gross_profit", "other_cost", "lead_to_customer", "click_to_lead"),
            "meaning": "the most a lead or click can cost, not a target; rates from closed cohorts"},
           {"break_even_cpl": cpl, "break_even_cpc": cpl * args.click_to_lead})


# --- Revenue (marketing-plan/references/budget-planning.md) --------------------

REVENUE_INPUTS = ("starting_arr", "arpc", "cac", "base_retention", "new_retention")
REVENUE_NOTE = "ARPC is monthly; CAC is blended; retention is revenue retention, kept separate for base and new"


def revenue_goal(args, parser):
    retained = args.starting_arr * args.base_retention
    required = max(Decimal(0), args.target_arr - retained)
    per_customer = args.arpc * 12 * args.new_retention
    customers = (required / per_customer).to_integral_value(ROUND_CEILING)
    budget = customers * args.cac
    report("new customers = ceil(max(0, target ARR - starting ARR * base retention) / "
           "(ARPC * 12 * new-customer retention)); acquisition budget = new customers * CAC",
           {**given(args, *REVENUE_INPUTS, "target_arr"), "note": REVENUE_NOTE},
           {"retained_starting_arr": retained, "required_retained_new_arr": required,
            "retained_arr_per_new_customer": per_customer, "new_customers": customers,
            "acquisition_budget": budget,
            "budget_with_10_to_20_percent_buffer": (budget * Decimal("1.1"), budget * Decimal("1.2")),
            "year_end_arr": retained + customers * per_customer})


def revenue_percent(args, parser):
    budget = args.starting_arr * args.share
    customers = (budget / args.cac).to_integral_value(ROUND_FLOOR)
    added = customers * args.arpc * 12
    year_end = args.starting_arr * args.base_retention + added * args.new_retention
    report("budget = ARR * share; new customers = floor(budget / CAC); added ARR = new customers * ARPC * 12; "
           "year-end ARR = starting ARR * base retention + added ARR * new-customer retention",
           {**given(args, *REVENUE_INPUTS, "share"), "note": REVENUE_NOTE},
           {"budget": budget, "new_customers": customers, "added_arr": added,
            "net_change": year_end - args.starting_arr, "year_end_arr": year_end})


# --- Market size (marketing-plan/references/market-sizing.md) ------------------

def times(*spans):
    """Multiply non-negative (low, high) ranges."""
    low = high = Decimal(1)
    for a, b in spans:
        low, high = low * a, high * b
    return low, high


def market_report(args, formula, names, result):
    assumptions = given(args, *names)
    warnings = ["One method is not reliable alone: run at least two and compare the same layer."]
    if not any(isinstance(v, tuple) and v[0] != v[1] for v in assumptions.values()):
        warnings.append("Every input is a single value: give the least certain one as LOW:HIGH and present a range.")
    report(formula, assumptions, result, warnings)


def market_bottom_up(args, parser):
    sam = times(args.buyers, args.annual_spend)
    market_report(args, "SAM = reachable buyers * annual spend; SOM (new ARR before churn) = SAM * capture rate",
                  ("buyers", "annual_spend", "capture"),
                  {"sam": sam, "som_new_arr": times(sam, args.capture)})


def market_search(args, parser):
    visits = times(args.searches, args.click_share)
    accounts = times(visits, args.visit_to_trial, args.trial_to_paid)
    market_report(args, "accounts per month = monthly searches * click share * visit-to-trial * trial-to-paid; "
                  "new ARR per year = accounts * 12 * annual spend (search channel only, before churn)",
                  ("searches", "click_share", "visit_to_trial", "trial_to_paid", "annual_spend"),
                  {"visits_per_month": visits, "new_accounts_per_month": accounts,
                   "new_arr_per_year": times(accounts, args.annual_spend, (12, 12))})


def market_competitor(args, parser):
    estimated = [args.estimated_competitors, args.staff, args.revenue_per_employee]
    if any(estimated) and not all(estimated):
        parser.error("--estimated-competitors, --staff and --revenue-per-employee go together")
    if not any(estimated) and not args.known_revenue:
        parser.error("give --known-revenue, or the three estimate options")
    known = sum(args.known_revenue or [], Decimal(0))
    low, high = times(*estimated) if all(estimated) else (Decimal(0), Decimal(0))
    market_report(args, "visible revenue = sum of known revenue + estimated competitors * staff each * "
                  "revenue per employee",
                  ("known_revenue", "estimated_competitors", "staff", "revenue_per_employee"),
                  {"visible_revenue": (known + low, known + high)})


def market_channel(args, parser):
    paid = [args.paid_budget, args.cpl, args.lead_to_paid]
    outbound = [args.outbound_accounts, args.meeting_rate, args.close_rate]
    for group, names in ((paid, "--paid-budget, --cpl and --lead-to-paid"),
                         (outbound, "--outbound-accounts, --meeting-rate and --close-rate")):
        if any(group) and not all(group):
            parser.error(f"{names} go together")
    if not any(paid + outbound):
        parser.error("give the paid options, the outbound options, or both")
    low = high = Decimal(0)
    if all(paid):
        budget, (cheap, costly), to_paid = paid
        low += budget[0] / costly * to_paid[0]
        high += budget[1] / cheap * to_paid[1]
    if all(outbound):
        a, b = times(*outbound)
        low, high = low + a, high + b
    whole = tuple(n.to_integral_value(ROUND_HALF_UP) for n in (low, high))
    year = (12, 12)
    market_report(args, "accounts per month = paid budget / CPL * lead-to-paid + outbound accounts * meeting rate * "
                  "close rate; new ARR per year = accounts * 12 * annual spend (before churn)",
                  ("annual_spend", "paid_budget", "cpl", "lead_to_paid",
                   "outbound_accounts", "meeting_rate", "close_rate"),
                  {"new_accounts_per_month": (low, high),
                   "new_arr_per_year": times((low, high), args.annual_spend, year),
                   "whole_accounts_per_month": whole,
                   "new_arr_per_year_whole_accounts": times(whole, args.annual_spend, year)})


# --- command line --------------------------------------------------------------

def build_parser():
    top = argparse.ArgumentParser(description="Marketing calculators. Rates are fractions (0.05) or percentages (5%%).",
                                  allow_abbrev=False)
    commands = top.add_subparsers(dest="command", required=True)

    def command(parent, name, action, summary):
        parser = parent.add_parser(name, help=summary, description=summary, allow_abbrev=False)
        parser.set_defaults(action=action, parser=parser)

        def option(flag, kind, about=None, **more):
            more.setdefault("required", "default" not in more)
            parser.add_argument(flag, type=kind, help=about, **more)
        return parser, option

    parser, option = command(commands, "ab-test", ab_test, "A/B sample size and duration")
    option("--baseline", open_rate, "current conversion rate")
    goal = parser.add_mutually_exclusive_group(required=True)
    goal.add_argument("--target", type=open_rate, help="rate to detect")
    goal.add_argument("--lift", type=lift, help="relative lift to detect: 20%% or 0.2 (5%% to 6%%). Write a drop as --lift=-10%%")
    option("--alpha", number("0.0001", "0.5"), "default 0.05, two-sided", default=Decimal("0.05"))
    option("--power", number("0.5", "0.9999"), "default 0.8", default=Decimal("0.8"))
    option("--variants", variants, "2 to 10, including the control", default=2, metavar="N")
    option("--daily-traffic", positive, "eligible visitors per day", default=None)
    option("--exposure", rate, "share of that traffic in the test (default 1)", default=None)

    _, option = command(commands, "payback", payback, "simple gross-margin payback")
    option("--cac", positive)
    option("--arpu", positive, "monthly")
    option("--margin", rate, "gross margin")

    _, option = command(commands, "cohort", cohort, "month in which a cohort recovers its CAC")
    option("--cac", positive)
    option("--margin", rate, "gross margin")
    option("--arpu", non_negative, "monthly: one value, or one per month", default=None, nargs="+")
    option("--paying", share, "share of original customers paying, one per month: 1 0.9 0.8", default=None,
           nargs="+")
    option("--revenue-per-original", non_negative, "monthly revenue per original customer, one per month",
           default=None, nargs="+")

    _, option = command(commands, "break-even", break_even, "highest affordable cost per lead and click")
    option("--gross-profit", positive, "expected per new customer over the chosen period")
    option("--lead-to-customer", rate)
    option("--click-to-lead", rate)
    option("--other-cost", non_negative, "other acquisition costs per new customer", default=Decimal(0))

    revenue = commands.add_parser("revenue", help="revenue target and budget", allow_abbrev=False)
    methods = revenue.add_subparsers(dest="method", required=True)
    for name, action, flag, kind, about in (
        ("goal", revenue_goal, "--target-arr", positive, "from a target ARR to a budget"),
        ("percent", revenue_percent, "--share", rate, "from a share of ARR to a year-end ARR"),
    ):
        _, option = command(methods, name, action, about)
        option("--starting-arr", non_negative if name == "goal" else positive)
        option(flag, kind)
        option("--arpc", positive, "monthly revenue per customer")
        option("--cac", positive, "blended")
        option("--base-retention", base_retention, "existing-base net revenue retention")
        option("--new-retention", new_retention, "new-customer revenue retention")

    market = commands.add_parser("market", help="market size; options take VALUE or LOW:HIGH",
                                 allow_abbrev=False)
    methods = market.add_subparsers(dest="method", required=True)
    amount, portion = span(positive), span(rate)

    _, option = command(methods, "bottom-up", market_bottom_up, "buyers * spend * capture")
    option("--buyers", amount)
    option("--annual-spend", amount)
    option("--capture", portion)

    _, option = command(methods, "search", market_search, "from search demand")
    option("--searches", amount, "per month")
    option("--click-share", portion)
    option("--visit-to-trial", portion)
    option("--trial-to-paid", portion)
    option("--annual-spend", amount)

    _, option = command(methods, "competitor", market_competitor, "from competitor revenue")
    option("--known-revenue", positive, "one value per competitor, separated by spaces", default=None, nargs="+")
    option("--estimated-competitors", amount, "how many more to estimate", default=None)
    option("--staff", amount, "per estimated competitor", default=None)
    option("--revenue-per-employee", amount, default=None)

    _, option = command(methods, "channel", market_channel, "from channel capacity")
    option("--annual-spend", amount)
    option("--paid-budget", amount, "per month", default=None)
    option("--cpl", amount, "cost per lead", default=None)
    option("--lead-to-paid", portion, default=None)
    option("--outbound-accounts", amount, "contacted per month", default=None)
    option("--meeting-rate", portion, default=None)
    option("--close-rate", portion, default=None)
    return top


def main(argv=None):
    args = build_parser().parse_args(argv)
    args.action(args, args.parser)


if __name__ == "__main__":
    main()
