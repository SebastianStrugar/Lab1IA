from scipy.spatial import distance
from utils import util
if __name__ == "__main__":
    file = open("file.txt")
    X=file.readline()
    Y=file.readline()
    X2=list(map(int,X.split()))
    Y2=list(map(int,Y.split()))
    print(util.Manhattan(X2,Y2))
    print(distance.cityblock(X2,Y2))
