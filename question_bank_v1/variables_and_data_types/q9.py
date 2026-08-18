"""
Explain with code why 0.1 + 0.2 == 0.3 is False in Python. Fix the comparison using round().
"""

import math

# floating points doesn't stored in binary so when added there is some tiny behaviour

print(round(0.1+0.2,1)==0.3)
print(math.isclose(0.1+0.2,0.3))