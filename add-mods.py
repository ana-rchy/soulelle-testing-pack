import os
import sys

file = open(sys.argv[2], "r")

for line in file:
    command = "packwiz {} add {}".format(sys.argv[1], line)
    os.system(command)
