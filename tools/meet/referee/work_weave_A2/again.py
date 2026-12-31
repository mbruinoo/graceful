"""the w=81 trees that stopped because the rows were too near each other for the correction: again, with more room and p kept"""
import build8;from t1 import *
build8.EDGE=1500;f=float(sys.argv[1]) if len(sys.argv)>1 else 1
go([(u,v,l) for (u,v),l in zip([(0,1),(1,2),(0,3),(0,4),(1,5),(2,6),(2,7)],[179990,180009,60800,60801,179991,2398456,179990])],4,603,300)
E9=[(0,1),(0,2),(0,3),(0,4),(0,5),(1,6),(1,7),(1,8),(1,9)]
go([(u,v,l) for (u,v),l in zip(E9,[150005,149600,90400,210001,269995,3481434,269995,90004,148601])],4,206,300)
go(SP(900001,900000,900000),4,7,300)
