# 2011/FactHash.py — ORIGINAL 2011 RELEASE (Python 2)
# Copyright 2011 Bobby Kramer
# Originally released under GPL; project license is now Apache-2.0
# (see ../LICENSE, ../NOTICE, ../COPYRIGHT).
#
# Historical source as published in 2011, kept here for comparison.
# Maintained Python 3 implementation: ../FactHash.py
# Historical examples: test.py (this folder)
#
#Given a block of a specific size, I *believe* (but can not prove), the resulting hash is always unique, assuming the MESSAGE is less than the block size
#When you take the number of coefficients from the factorials, and multiply them one by one, we get a unique number
#this algorithm should guarantee 256 bytes (or 2048 bits) of security.
#When the key is XORed with the original block, it then becomes 
import array
class FactHash:
    PART_BLOCK_SIZE_BYTES = 256 #Number of bytes in a block to hash at once. In theory, if the Message M is less than this, the resulting has
                                #will be unique
    
    #finds coefficient 
    def __findCoefficient(self,k, total):
        return total/k
    
    #calculate factorial, but only once
    def __factorialAddUntilHitsTotal(self,total):
        n = long(1)
        cnt = 0
        while n <= total:
            #keep multiplying until its more than total
            n = n*long(cnt+1)
            cnt = cnt+1
        #return the highest factorial
        return cnt-1
    
    #convert string input to hex for, for number calculations
    def __toHex(self,s):
        lst = []
        for ch in s:
            hv = hex(ord(ch)).replace('0x', '').replace('L','')
            if len(hv) == 1:
                hv = '0'+hv
            lst.append(hv)        
        return reduce(lambda x,y:x+y, lst)

    #creates factorial array of 1!...n! so we have the values pre-computed, and easy access for later
    def __createFacts(self):
        facts = {}
        tmp =1
        #Create/store MORE than enough factorials for a 2048 bit number anyhow, increase this if you
        #increase the block-size
        for i in range(1,1000 ):    
            tmp = i*tmp        
            facts[i-1] = tmp
        #finally return the array of factorials
        return facts
    
    #creates a, in theory unique hash based on a block size
    def __findCoeHexString(self, n, factArr):
        BLOCK_SIZE = self.PART_BLOCK_SIZE_BYTES * 2# number of hex digits
        b=len(str(n).replace('0x','').replace('L','')) #
        #create some deterministic randomness in coeMult, by starting it with n before it's been padded
        coeMult = long(n,16)
        #set temporary N, for later, when subtracting
        tmpN = long(n,16)
        #Make the string the block size, by padding it with itself until it is
        if b < BLOCK_SIZE:
            #only if we need to pad, allow for one more space, by making BLOCK_SIZE larger
            #this results in maximum variance when calculating the coefficient string.
            BLOCK_SIZE += 1
            #only if its smaller than block size, do we need to worry
            while b <= (BLOCK_SIZE):                
                #append to the string, remove 0x for hex
                n = n +   "0"
                #since were using hex, we know each string length is 4 bits
                b=len(str(n).replace('0x','').replace('L',''))
        #convert our hex number to long so we can compute values for it
        #also do a substring, so its not longer than the BLOCK_SIZE, this makes our cofficient string the number of bits we want to returnt
        n=long(n[:BLOCK_SIZE].replace('0x','').replace('L',''),16)
        if n == 0 :
            print "N can not be 0"
        #get highest factor
        highestFact = self.__factorialAddUntilHitsTotal(n)
        #need the highest factor to compute a unique value
        highestTmpFact = highestFact
        #create our coefficient string
        #iterate through the factorial factors
        while highestFact > 0:
            #find k! from our hashed array
            k=factArr[highestFact-1]
            #find the coefficient of that factorial
            coe = self.__findCoefficient(k, n)
            #sum up the total
            total = k * long(coe)
            #Generate unique "key" or put another way, the coefficents made into a unique value and multiplied by itself
            coeMult =   ( coeMult *  self.__UniqueVal(coe,highestFact,highestTmpFact) )+1
            #IMPORTANT
            #if total is n >= total, then subtract that total from n, and interate down to the next lowest factorial
            if n >= total:
                n = n-total
            highestFact = highestFact -1    
        #finally subtract original N (from start of function) squared to create some more randomness
        coeMult = coeMult - ( (2*tmpN*highestTmpFact)+1)
        #finally return the coefficient string
        return hex(coeMult).replace('0x','').replace('L','')
    
    #Finds a unique value given x,y and a
    #a has to = the max value of y + 1
    def __UniqueVal(self,x,y,a):
            return ((long(a+1)*long(x))+long(y))+1
        
    #Perform the Xor Operation on the hexidecimal input
    #this produces a hex digest for one block 
    def __doXorOnHex(self,num, blk):
        #assign block size to the same as our coefficient number, so that we have a value to XOR with with close to the same number of bits
        BLOCK_SIZE = len(str(num).replace('0x','').replace('L',''))
        b=len(str(blk).replace('0x','').replace('L','')) #
        #idea here, is to make pad our block so it can XOR with the number on all bits (well, most)
        if b < BLOCK_SIZE:
            #only if its smaller than block size, do we need to worry
            while b <= (BLOCK_SIZE):
                #append to the string, remove 0x for hex
                blk = blk + str(blk).replace('0x','').replace('L','') 
                #since were using hex, we know each string length is 4 bits
                b=len(str(blk).replace('0x','').replace('L',''))
            #convert our hex number to long so we can compute values for it
            #also do a substring, so its not longer than the BLOCK_SIZE, this makes our cofficient string the number of bits we want to returnt
        blk=blk[:BLOCK_SIZE].replace('0x','').replace('L','')
        #finally, perform xor on the numbers to create the part of the hash
        zor = ( long(blk, 16)) ^ (long(num,16) )
        return zor
    
    #test strings of characters repeating
    def charTest(self): 
        cnt =0
        strChar ="a"
        strRange = "a"
        for i in range(0,20000):
            strRange = strRange + strChar
            ret = self.hexDigestString(strRange)
            print ret

    #returns hex digest of a list of numbers for ocmparison
    def numTest(self):
        factArr = self.__createFacts()        
        #for loop to go through a range of numbers
        for i in range(long(1),long(65535) ):
            #find return value for the given i value
            ret = self.hexDigestNum(i,factArr)
            #print the return
            print ret

    #returns the hex digest of a number   
    def hexDigestNum(self,inputNum, factArr=None):
        #whether or not to display output, or to return it
        #if factArr IS defined, then no need to create it every time it's called
        if factArr == None:
            factArr = self.__createFacts()
        hk = str(hex(inputNum)).replace('0x','').replace('L','')
        #get the coefficient string
        resultCoe= self.__findCoeHexString(hk, factArr)
        #parse/XOR return value from the resultCoe
        ret= str(hex(long(self.__doXorOnHex(resultCoe,hk)))).replace('0x','').replace('L','')
        #based on whether or not this was called from another function, we return differently
        #or just print output
        return ret

    #Takes string as input returns a hex digest for it
    def hexDigestString(self,strInput):
        factArr = self.__createFacts() #create factorials
        BLOCK_SIZE =  self.PART_BLOCK_SIZE_BYTES  * 2#Number of hex digits
        result = long(0) #initialize the result varible to 0 to start
        c = self.__toHex(strInput)
        #read whole block (string less than block size)
        if len(c) <= BLOCK_SIZE:
            #print "LESS THAN BLOCK"
            ret= self.__findCoeHexString(c, factArr)
            result = long(self.__doXorOnHex(ret, c))
        else:
            #if string is greater than our block size
            while len(c) > 0:
                if long(result) == 0: #first time
                    ret= self.__findCoeHexString(c[:BLOCK_SIZE], factArr)
                    result = long(self.__doXorOnHex(ret, c))
                    #create our previous result to be XORed as a part
                    #this will change WAY more bits this way, in the resulting COMBINED hash
                    tmpResult = str(hex(result)).replace('0x','').replace('L','')
                    #remove block-part we just hashed from out original variable
                    c = c[BLOCK_SIZE:]
                else:                    
                    #calculate coefficient
                    ret= __findCoeHexString(c[:BLOCK_SIZE], factArr)
                    #doXOR on block size
                    result = long(self.__doXorOnHex(ret, c))
                    #xor with previous block part
                    result = result  ^ (long(tmpResult,16) >> 1) ^ long(tmpResult,16)
                    #XOR reverse previous result with current result to produce string in hex, but reversed
                    #this will change WAY more bits this way, in the resulting COMBINED hash
                    tmpResult = str(hex(result)).replace('0x','').replace('L','')
                    #remove block-part we just hashed from out original variable
                    c = c[BLOCK_SIZE:]
        return hex(result).replace('0x','').replace('L','')
        
    #Takes file input, and prints the resulting hash for the file when completed
    def hexDigestFile(self, fileInput):
        factArr = self.__createFacts() #create factorial
        BLOCK_SIZE =  self.PART_BLOCK_SIZE_BYTES  #Number of bytes
        result = long(0) #initialize result to 0
        #open file to hash
        f = open(fileInput, 'rb')
        #seek to point 0
        f.seek(0)
        #read a whole block
        blk = f.read(BLOCK_SIZE)
        #while the file has not hit EOF
        while len(blk) != False :
            #take characters from file, and turn it into hex
            c= self.__toHex(blk)
            #get the coefficient string, store it in ret
            ret= self.__findCoeHexString(c, factArr)
            #perform xor operations on data and original block
            #if its the first block (and since were pulling from a file)
            #we build it by parts
            if long(result) != 0:
                #XOR reverse previous result with current result to produce string in hex, but reversed
                #this will change WAY more bits this way, in the resulting COMBINED hash
                tmpResult = str(hex(result)).replace('0x','').replace('L','')
                #IMPORTANT, Mixes up the bits!
                #finally do xor
                result = long(self.__doXorOnHex(ret, c)) ^ (long(tmpResult,16) >> 1) ^ long(tmpResult,16)
            else:
                #if this is the FIRST block
                result = long(self.__doXorOnHex(ret, c))
            #read another block from file
            blk = f.read(BLOCK_SIZE)
        return hex(result).replace('0x','').replace('L','')
