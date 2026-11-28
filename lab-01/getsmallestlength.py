def getsmallestlength(ring, smallestlength):
    lastpoint = None
    for point in ring:
        length = smallestlength
        if lastpoint is not None:
            length = math.sqrt(point.sqrDist(lastpoint))
        lastpoint = point
        if length < smallestlength:
            smallestlength = length
    return smallestlength