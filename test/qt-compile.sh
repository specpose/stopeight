#!/bin/sh
g++ -I/usr/include/qt5/QtWidgets -I/usr/include/qt5 -fPIC -lQt5Widgets -lQt5Gui -lQt5Core $1
