import sys
import numpy
import pandas
import sklearn
import matplotlib
import langgraph

print('Python:', sys.version)
print('Executable:', sys.executable)
print('NumPy:', numpy.__version__)
print('Pandas:', pandas.__version__)
print('Scikit-learn:', sklearn.__version__)
print('LangGraph:', langgraph.__version__ if hasattr(langgraph, '__version__') else 'Installed')
print('Environment OK')
