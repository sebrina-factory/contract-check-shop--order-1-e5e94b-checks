from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'requested_cents': 500, 'paid_cents': 1000}) == 500

def test_calculate_refund_amount_example_1():
    assert _f()(**{'requested_cents': 1500, 'paid_cents': 1000}) == 1000

def test_calculate_refund_amount_example_2():
    assert _f()(**{'requested_cents': 1000, 'paid_cents': 1000}) == 1000


# --- examiner's edge cases ---
def test_refund_requested_less_than_paid():
    assert _f()(requested_cents=500, paid_cents=1000) == 500


def test_refund_requested_equal_paid():
    assert _f()(requested_cents=1000, paid_cents=1000) == 1000


def test_refund_requested_greater_than_paid():
    assert _f()(requested_cents=1500, paid_cents=1000) == 1000


def test_refund_requested_one_cent_before_limit():
    # requested is just 1 cent less than paid
    assert _f()(requested_cents=999, paid_cents=1000) == 999


def test_refund_requested_one_cent_after_limit():
    # requested is just 1 cent more than paid
    assert _f()(requested_cents=1001, paid_cents=1000) == 1000


def test_refund_requested_zero():
    assert _f()(requested_cents=0, paid_cents=1000) == 0


def test_refund_paid_zero():
    # cannot refund more than what was paid
    assert _f()(requested_cents=500, paid_cents=0) == 0


def test_refund_both_zero():
    assert _f()(requested_cents=0, paid_cents=0) == 0


def test_refund_large_values():
    # very large numbers, still capped at paid amount
    assert _f()(requested_cents=10_000_000, paid_cents=9_999_999) == 9_999_999
