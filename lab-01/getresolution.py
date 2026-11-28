def getResolution(layer):
    features = layer.getFeatures()
    smallestLength= 1000
    nofeatures= 0
    for feature in features:
        geom = feature.geometry()
        nofeatures +=1
        geotype = ""
        if geom.wkbType() == QgsWkbTypes.MultiPolygon:
            geotype = "MultiPolygon"
            x = geom.asMultiPolygon()
            numPts = 0
            for polyg in x:
                for ring in polyg:
                    numPts += len(ring)
                    smallestLength = getsmallestlength(ring,smallestLength)
    print("smallest distinguishable length : " +
str(smallestLength) + " in "+ str(nofeatures) +" " + geotype+"features")