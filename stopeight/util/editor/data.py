from numpy import ndarray
import numpy
#todo make static call
#no module dependency here, so copy of print(array_instance.dtype)
Vectors_dtype = numpy.dtype({'names': ['x', 'y', 'type', 'tct_type', 'cov_type'], 'formats': ['<f8', '<f8', '<u4', '<u4', '<u4'], 'offsets': [0, 8, 16, 20, 24], 'itemsize': 32})

class ScribbleData(ndarray):
    def __init__(self,*args,**kwargs):
        for tc in range(len(self)):
            self[tc]['type'] = 0
            self[tc]['tct_type'] = 0
            self[tc]['cov_type'] = 0

class WaveData(ndarray):
    pass
