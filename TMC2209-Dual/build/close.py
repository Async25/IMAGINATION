from cli import *
print(cli("session","close","--session",open(sys.argv[1] if len(sys.argv)>1 else "sid").read(),"--destroy"))
