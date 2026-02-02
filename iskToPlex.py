from loss import iskLost

iskPerPlex =4693000
#iskPerLoss = 150000
iskLost= iskLost()


def plexPerLoss():
    print(f"isk lost was {iskLost}")
    plexLost = iskLost/iskPerPlex
    return plexLost

