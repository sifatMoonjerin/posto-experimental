'''
Parameters required for the code
'''
import os,sys

'''
Please add the following line in ~/.bashrc
export MNTR_BB_ROOT_DIR = <YOUR PROJECT ROOT>
'''

PROJECT_ROOT = os.environ['MNTR_BB_ROOT_DIR']
sys.path.append(PROJECT_ROOT)

LIB_PATH=PROJECT_ROOT+'/'+'lib/'
SRC_PATH=PROJECT_ROOT+'/'+'src/'
OUTPUT_PATH=PROJECT_ROOT+'/'+'output/'
PICKLE_PATH=PROJECT_ROOT+'/'+'pickles/'
DATA_PATH=PROJECT_ROOT+'/'+'data/'


PICKLE_FLAG=True
REFINE=True

B=100000
c=0.99

VIZ_PER_COVERAGE=20

ARTIFACT_EVAL=True

# Here: please choose the figure to regenerate
FIG='7(d)' # Choose from {3(a), 3(b), 3(c), 4(a), 4(b), 4(c), 4(d), 5(a), 5(b), 5(c), 5(d)}

if ARTIFACT_EVAL==False:
    

    # Jet
    PROBABILITY_LOG=11
    DT=0.01
    DELTA_STATE=0.002
    DELTA_LOG=0.02
else:
    if FIG=='4(a)':
        PROBABILITY_LOG=5
        DT=0.01
        DELTA_STATE=0.002
        DELTA_LOG=0.02
        print("Parameters set for fig. 4(a)")
    elif FIG=='4(b)':
        PROBABILITY_LOG=5
        DT=0.01
        DELTA_STATE=0.002
        DELTA_LOG=0.04
        print("Parameters set for fig. 4(b)")
    elif FIG=='4(c)':
        PROBABILITY_LOG=3
        DT=0.01
        DELTA_STATE=0.002
        DELTA_LOG=0.02
        print("Parameters set for fig. 4(c)")
    elif FIG=='4(d)':
        PROBABILITY_LOG=3
        DT=0.01
        DELTA_STATE=0.002
        DELTA_LOG=0.04
        print("Parameters set for fig. 4(d)")
    elif FIG=='3(a)' or FIG=='3(c)' or FIG=='3(b)':
        PROBABILITY_LOG=5
        DT=0.01
        DELTA_STATE=0.002
        DELTA_LOG=0.02
        print("Parameters set for fig. 3(a..c)")
    elif FIG=='5(a)':
        PROBABILITY_LOG=3
        DT=0.01
        DELTA_STATE=0.004
        DELTA_LOG=0.2
        print("Parameters set for fig. 5(a)")
    elif FIG=='5(b)':
        PROBABILITY_LOG=3
        DT=0.01
        DELTA_STATE=0.004
        DELTA_LOG=0.4
        print("Parameters set for fig. 5(b)")
    elif FIG=='5(c)':
        PROBABILITY_LOG=1
        DT=0.01
        DELTA_STATE=0.004
        DELTA_LOG=0.2
        print("Parameters set for fig. 5(c)")
    elif FIG=='5(d)':
        PROBABILITY_LOG=1
        DT=0.01
        DELTA_STATE=0.004
        DELTA_LOG=0.4
        print("Parameters set for fig. 5(d)")
    elif FIG=='6(a)' or FIG=='6(c)' or FIG=='6(b)':
        PROBABILITY_LOG=5
        DT=0.001
        DELTA_STATE=0.002
        DELTA_LOG=0.03
        print("Parameters set for fig. 6(a..c)")
    elif FIG=='7(a)':
        PROBABILITY_LOG=5
        DT=0.001
        DELTA_STATE=0.002
        DELTA_LOG=0.03
        print("Parameters set for fig. 7(a)")
    elif FIG=='7(b)':
        PROBABILITY_LOG=5
        DT=0.001
        DELTA_STATE=0.002
        DELTA_LOG=0.04
        print("Parameters set for fig. 7(b)")
    elif FIG=='7(c)':
        PROBABILITY_LOG=3
        DT=0.001
        DELTA_STATE=0.002
        DELTA_LOG=0.03
        print("Parameters set for fig. 7(c)")
    elif FIG=='7(d)':
        PROBABILITY_LOG=3
        DT=0.001
        DELTA_STATE=0.002
        DELTA_LOG=0.04
        print("Parameters set for fig. 7(d)")
    else:
        print("No such figures found!")
        exit(0)
    

