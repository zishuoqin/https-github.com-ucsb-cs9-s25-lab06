# testFile.py
import pytest
from Apartment import Apartment
from lab06 import mergesort, ensureSortedAscending, getBestApartment, getWorstApartment, getAffordableApartments

def make_sample_list():
    a0 = Apartment(1115, 215, "bad")
    a1 = Apartment(950, 215, "average")
    a2 = Apartment(950, 215, "excellent")
    a3 = Apartment(950, 190, "excellent")
    a4 = Apartment(900, 190, "excellent")
    a5 = Apartment(500, 250, "bad")
    return [a0, a1, a2, a3, a4, a5]

def test_constructor_and_getters():
    a = Apartment(1204, 200, "bad")
    assert a.getRent() == 1204
    assert a.getMetersFromUCSB() == 200
    assert a.getCondition() == "bad"

def test_details_exact_format():
    a = Apartment(1204, 200, "bad")
    expected = "(Apartment) Rent: $1204, Distance From UCSB: 200m, Condition: bad"
    assert a.getApartmentDetails() == expected

def test_operator_ordering_primary_rent():
    a = Apartment(800, 300, "bad")
    b = Apartment(900, 100, "excellent")
    assert a < b
    assert b > a

def test_operator_ordering_secondary_distance():
    a = Apartment(900, 100, "bad")
    b = Apartment(900, 200, "excellent")
    assert a < b

def test_operator_ordering_tertiary_condition():
    a = Apartment(900, 200, "excellent")
    b = Apartment(900, 200, "average")
    c = Apartment(900, 200, "bad")
    assert a < b < c
    assert c > b > a
    assert a == Apartment(900, 200, "excellent")

def test_ensure_sorted_and_mergesort():
    lst = make_sample_list()
    assert ensureSortedAscending(lst) is False
    mergesort(lst)
    assert ensureSortedAscending(lst) is True

def test_best_and_worst():
    lst = [
        Apartment(1200, 200, "average"),
        Apartment(1200, 200, "excellent"),
        Apartment(1000, 100, "average"),
        Apartment(1000, 215, "excellent"),
        Apartment(700, 315, "bad"),
        Apartment(800, 250, "excellent"),
    ]
    assert getBestApartment(lst) == "(Apartment) Rent: $700, Distance From UCSB: 315m, Condition: bad"
    assert getWorstApartment(lst) == "(Apartment) Rent: $1200, Distance From UCSB: 200m, Condition: average"

def test_affordable_basic_and_empty():
    lst = [
        Apartment(1115, 215, "bad"),
        Apartment(970, 215, "average"),
        Apartment(950, 215, "average"),
        Apartment(950, 190, "excellent"),
        Apartment(900, 190, "excellent"),
        Apartment(500, 250, "bad"),
    ]
    s = getAffordableApartments(lst, 950)
    expected = "\n".join([
        "(Apartment) Rent: $500, Distance From UCSB: 250m, Condition: bad",
        "(Apartment) Rent: $900, Distance From UCSB: 190m, Condition: excellent",
        "(Apartment) Rent: $950, Distance From UCSB: 190m, Condition: excellent",
        "(Apartment) Rent: $950, Distance From UCSB: 215m, Condition: average",
    ])
    assert s == expected

    s2 = getAffordableApartments([Apartment(2000, 100, "excellent")], 1500)
    assert s2 == ""
