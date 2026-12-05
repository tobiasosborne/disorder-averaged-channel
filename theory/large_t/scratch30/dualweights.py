from barrier import *
import sys
b=Barrier(Path("witness")/sys.argv[1]);t=F(sys.argv[2]);s=F(sys.argv[3])
print(" ".join(str(up(v*2**48)) for v in b.at(t-s)))
