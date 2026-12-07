# AI-assisted (ChatGPT), checked and tested by me.
import pytest
# AI-assisted (ChatGPT), checked and tested by me.
import algorithms
import billing
import models
import vps
from models import (
    StandardParcel,
    ExpressParcel,
    FragileParcel,
)


def test_parcel_billable_kg():
    parcel = StandardParcel("VPS1001", "Durga", "Madurai", 2.5)
    assert parcel.billable_kg() == 3


def test_parcel_charges():
    standard = StandardParcel("VPS1001", "Durga", "Madurai", 2.5)
    express = ExpressParcel("VPS1002", "Arun", "Chennai", 3)
    fragile = FragileParcel("VPS1003", "Priya", "Trichy", 1.5)

    assert standard.charge() == 100
    assert express.charge() == 150
    assert fragile.charge() == 105
    # AI-assisted (ChatGPT), checked and tested by me.
from models import InvalidStatusError


def test_parcel_status_history():
    parcel = StandardParcel("VPS1004", "Durga", "Madurai", 2.5)

    parcel.advance()
    parcel.advance()
    parcel.advance()

    assert parcel.status == "DELIVERED"
    assert parcel.history == [
        "BOOKED",
        "IN_TRANSIT",
        "OUT_FOR_DELIVERY",
        "DELIVERED",
    ]


def test_invalid_status_transition():
    parcel = StandardParcel("VPS1005", "Durga", "Madurai", 2.5)

    with pytest.raises(InvalidStatusError):
        parcel.mark_returned()
        # AI-assisted (ChatGPT), checked and tested by me.
from models import Hub, make_parcel


def test_hub_add_find_and_filter():
    hub = Hub("Trichy Hub")
    p1 = make_parcel("VPS1010", "Durga", "Madurai", 2.5, "standard")
    p2 = make_parcel("VPS1011", "Arun", "Chennai", 3, "express")
    p3 = make_parcel("VPS1012", "Priya", "Madurai", 1.5, "fragile")

    hub.add(p1)
    hub.add(p2)
    hub.add(p3)

    assert len(hub) == 3
    assert hub.find("VPS1010") is p1
    assert hub.find("VPS9999") is None
    assert [p.parcel_id for p in hub.parcels_for("Madurai")] == [
        "VPS1010", "VPS1012"
    ]


def test_hub_duplicate_id():
    hub = Hub("Trichy Hub")
    parcel = make_parcel("VPS1013", "Durga", "Madurai", 2, "standard")
    hub.add(parcel)

    with pytest.raises(ValueError, match="Duplicate parcel id"):
        hub.add(parcel)


def test_hub_revenue_excludes_returned():
    hub = Hub("Trichy Hub")
    p1 = make_parcel("VPS1014", "Durga", "Madurai", 2.5, "standard")
    p2 = make_parcel("VPS1015", "Arun", "Chennai", 3, "express")

    hub.add(p1)
    hub.add(p2)
    p2.advance()
    p2.mark_returned()

    assert hub.total_revenue() == 100
    # AI-assisted (ChatGPT), checked and tested by me.
def test_hub_status_count_and_iteration():
    hub = Hub("Trichy Hub")

    p1 = make_parcel("VPS1020", "Durga", "Madurai", 2.5, "standard")
    p2 = make_parcel("VPS1021", "Arun", "Chennai", 3, "express")

    hub.add(p1)
    hub.add(p2)

    p1.advance()

    assert hub.count_by_status() == {
        "IN_TRANSIT": 1,
        "BOOKED": 1,
    }

    assert [p.parcel_id for p in hub] == [
        "VPS1020",
        "VPS1021",
    ]
    # AI-assisted (ChatGPT), checked and tested by me.
def test_round_up_kg_rounds_up():
    import billing
    assert billing.round_up_kg(2.3) == 3
    # AI-assisted (ChatGPT), checked and tested by me.
def test_chargeable_weight_uses_higher_weight():
    import billing
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    # AI-assisted (ChatGPT), checked and tested by me.
def test_parse_amount_with_comma():
    import billing
    assert billing.parse_amount("Rs 1,250") == 1250
    # AI-assisted (ChatGPT), checked and tested by me.
def test_discount_percent_includes_threshold():
    import billing
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(20000) == 10
    # AI-assisted (ChatGPT), checked and tested by me.
def test_add_line_starts_new_list_each_time():
    import billing

    first = billing.add_line("Delivery", 100)
    second = billing.add_line("Packing", 50)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["description"] == "Packing"
    # AI-assisted (ChatGPT), checked and tested by me.
def test_invoice_total_includes_first_line():
    import billing

    lines = [
        {"description": "Delivery", "amount": 3000},
        {"description": "Packing", "amount": 2500},
    ]

    result = billing.invoice_total(lines)

    assert result["subtotal"] == 5500
    assert result["discount"] == 275
    assert result["gst"] == 940
    assert result["total"] == 6165
    # AI-assisted (ChatGPT), checked and tested by me.
def test_invoice_total_empty_lines():
    import billing

    result = billing.invoice_total([])

    assert result == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0,
    }
    # AI-assisted (ChatGPT), checked and tested by me.
def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_merge_sort_sorts_numbers():
    assert algorithms.merge_sort([5, 2, 8, 1]) == [1, 2, 5, 8]
    # AI-assisted (ChatGPT), checked and tested by me.
def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out