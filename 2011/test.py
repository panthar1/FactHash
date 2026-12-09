# FactHash — 2011 ORIGINAL example script (Python 2)
# Copyright 2011 Bobby Kramer
# Originally released under GPL; project license is now Apache-2.0
# (see ../LICENSE, ../NOTICE, ../COPYRIGHT).
#
# Historical companion to 2011/FactHash.py.
# Kept for comparison with the maintained tree in the repo root.
# For the current Python 3 API, use:  ../test.py  and  ../FactHash_Tests.py
#
# File contains test functions as examples
# for your own experiments/implementation of FactHash algorithm
def testFile():
    from FactHash import *
    a = FactHash()
    fileInput = 'anchor.rar'
    ret = a.hexDigestFile(fileInput)
    print str(len(ret)*4) + " Bit hash returned below:"
    print ret
    
def testStr():
    from FactHash import *
    a = FactHash()
    ret = a.hexDigestString("This is a test str!")
    print str(len(ret)*4) + " Bit hash returned below:"
    print ret
        
def testSingleNum():
    from FactHash import *
    a = FactHash()
    inputNum = 6912
    ret =a.hexDigestNum(inputNum)
    print str(len(ret)*4) + " Bit hash returned below:"
    print ret

# These two functions just iterate through different test methods
def testAllNums():
    from FactHash import *
    a = FactHash()
    a.numTest()
def testChars():
    from FactHash import *
    a = FactHash()
    a.charTest()
