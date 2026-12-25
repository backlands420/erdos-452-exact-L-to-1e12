#!/bin/bash
cd ~/w/e452; ./w452 $1 $2 15 > ch/r_$1.txt 2> ch/e_$1.txt && echo "$1 done" >> ch/done.txt
