from typing import List
from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pointsSorted = []
        for i, point in enumerate(points):
            distance = sqrt(point[0] ** 2 + point[1] ** 2)
            ref = (point, distance)
            insertedAt = 0
            while True:
                if insertedAt == len(pointsSorted):
                    pointsSorted.append(ref)
                    break
                if ref[1] <= pointsSorted[insertedAt][1]:
                    pointsSorted.insert(insertedAt, ref)
                    break
                insertedAt += 1
        if len(pointsSorted) >= k:
            pointsReturned = []
            for ref in pointsSorted:
                pointsReturned.append(ref[0])
                if len(pointsReturned) == k:
                    return pointsReturned
