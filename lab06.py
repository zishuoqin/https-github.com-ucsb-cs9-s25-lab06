# lab06.py

from Apartment import Apartment

def mergesort(apartmentList):
    if apartmentList is None:
        return
    n = len(apartmentList)
    if n < 2:
        return

    temp = [None] * n

    def merge_sort(lo, hi):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        merge_sort(lo, mid)
        merge_sort(mid, hi)
        i, j, k = lo, mid, lo
        while i < mid and j < hi:
            if apartmentList[i] < apartmentList[j]:
                temp[k] = apartmentList[i]
                i += 1
            else:
                temp[k] = apartmentList[j]
                j += 1
            k += 1
        while i < mid:
            temp[k] = apartmentList[i]
            i += 1; k += 1
        while j < hi:
            temp[k] = apartmentList[j]
            j += 1; k += 1
        for t in range(lo, hi):
            apartmentList[t] = temp[t]

    merge_sort(0, n)


def ensureSortedAscending(apartmentList):
    if apartmentList is None:
        return True
    for i in range(len(apartmentList) - 1):
        if apartmentList[i+1] < apartmentList[i]:
            return False
    return True


def getBestApartment(apartmentList):
    mergesort(apartmentList)
    return apartmentList[0].getApartmentDetails()


def getWorstApartment(apartmentList):
    mergesort(apartmentList)
    return apartmentList[-1].getApartmentDetails()


def getAffordableApartments(apartmentList, budget):
    mergesort(apartmentList)
    affordable = [a for a in apartmentList if a.getRent() <= budget]
    lines = [a.getApartmentDetails() for a in affordable]
    return "\n".join(lines)
