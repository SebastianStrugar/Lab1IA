def Manhattan(X,Y):
    s=0
    for i in range (len(X)):
        s=s+abs(X[i]-Y[i])
    return s