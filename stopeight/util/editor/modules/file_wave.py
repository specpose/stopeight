# Copyright (C) 2017 Fassio Blatter

from PyQt5.QtWidgets import QFileDialog,QInputDialog
from stopeight.util.editor.data import WaveData

import numpy
import sys

import stopeight.logging as log

def _getChannel_integer(spf,filename,channel_num=0,total_channels=1):
    dt=None
    fconverter=lambda a:a
    sampwidth = int(spf["bits_per_sample"][0]/8)
    if spf["audio_fmt"]==1:
        if sampwidth==1:
            #8bit unsigned
            dt=numpy.uint8
            fconverter=lambda a: ((a/255.0) - 0.5) *2
        elif sampwidth==2:
            #16bit signed
            dt=numpy.int16
            fconverter=lambda a: a / 32767.0
        else:
            raise Exception("Integer Format of Subchunk 1 not recognised.")
    elif spf["audio_fmt"]==1:
        if sampwidth==4:
            #32bit float
            dt=numpy.float32
        elif sampwidth==8:
            #64bit float
            dt=numpy.float64
        else:
            raise Exception("Float Format of Subchunk 1 not recognised.")
    else:
        raise Exception("Only stereo uncompressed Integer or Float PCM are supported.")
    assert type(channel_num) is int
    assert type(total_channels) is int
    f = open(filename, 'r')
    arr = numpy.fromfile(f, dtype=dt, count=spf["data_size"][0], sep='', offset=44)
    f.close()
    converted = fconverter(arr)
    return converted.view(WaveData)

def _selectChannel(spf):
    from stopeight.util.editor.runnable import EditorApp
    n = spf["num_channels"][0]
    channels = ['{}'.format(i) for i in range(n)]
    channel_num, ok = QInputDialog().getItem(EditorApp().window,"Select Channel","Channel:",channels,0,False)
    if ok:
        return int(channel_num),int(n)
    else:
        return 0,int(n)

def _open(filename):
    log.setLevel(log.INFO)

    from stopeight.util import WAV
    spf = WAV.import_header(filename)
    channels = _selectChannel(spf)
    samples = _getChannel_integer(spf,filename,*channels)
    log.debug("wave ndarray is "+str(type(samples)))
    log.info("Length of samples in track "+str(len(samples)))
    return samples

def open_WAV():
    log.setLevel(log.INFO)
    from stopeight.util.editor.runnable import EditorApp
    filename = QFileDialog.getOpenFileName(EditorApp().window)
    assert type(filename[0]) == str
    assert len(filename[0]) != 0
    log.info("Opening "+str(filename[0]))
    samples = _open(filename[0])
    return samples
open_WAV.__annotations__ = {'return': WaveData}
