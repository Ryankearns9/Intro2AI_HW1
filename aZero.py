#Student Name: Ryan Kearns
#Student ID: <Your ID>

import pandas as pd
import numpy as np
import scipy
import A0_Utils as A0
import random

## Question 1 - Basics

def add(a, b):
    # See Question 1a
    if (isinstance(a, int) or isinstance(a, float)) and (isinstance(b, int) or isinstance(b, float)):
        return a+b
    elif isinstance(a, list) and isinstance(b, list):
        return a+b
    elif isinstance(a, str) or isinstance(b, str):
        return str(a) + str(b)
    else:
        print("Error!")
        return None

def calcMyGrade(AssignmentScores, MidtermScores, PracticumScores, ICAScores, Weights):
    # See Question 1b
    AssignmentScore = sum(AssignmentScores)/len(AssignmentScores)
    MidtermScore = sum(MidtermScores)/len(MidtermScores)
    PracticumScore = sum(PracticumScores)/len(PracticumScores)
    ICAScore = sum(ICAScores)/len(ICAScores)
    Weights = [x / 100 for x in Weights]
    return AssignmentScore*Weights[0] + MidtermScore*Weights[1] + PracticumScore*Weights[2] + ICAScore*Weights[3]


## Question 2 - Classes

class node:
    # See Question 2a
    def __init__(self,key,value) -> object:
        self._key = key
        self._value = value
        self._leftchild = None
        self._rightchild = None
        
    def getKey(self):
        return self._key
        
    def getValue(self):
        return self._value
        
    def getChildren(self):
        return [self._leftchild,self._rightchild]
        
    def assignLeftChild(self, child):
        self._leftchild = child
        
    def assignRightChild(self, child):
        self._rightchild = child
        
    def inOrderTraversal(self):
        outputList = [self.getValue()]
        if self._leftchild != None:
            outputList = self._leftchild.inOrderTraversal() + outputList
        if self._rightchild != None:
            outputList = outputList + self._rightchild.inOrderTraversal()
            
        
        return outputList

        

class queue:
    # See Question 2b
    def push(self,value):
        self._internalList.append(value)
        
    def pop(self):
        if self.checkSize() > 0:
            return self._internalList.pop(0)
        else:
            return None

    def checkSize(self):
        return len(self._internalList)
    def __init__(self) -> object:
        self._internalList = []
        pass

## Question 3 - Libraries

def generateMatrix(numRows, numcolumns, minVal, maxVal):
    # See Question 3ai
    arrayList = []
    for i in range(numRows):
        newCol = []
        for q in range(numcolumns):
            newCol.append(random.uniform(minVal,maxVal))
        arrayList.append(newCol)
    return np.array(arrayList)
            

def multiplyMat(m1, m2):
    # See Question 3a_ii
    
    if len(m1) == 0 or len(m2) == 0:
        return None
    
    m1Cols = len(m1[0])
    m1Rows = len(m1)
    m2Cols = len(m2[0])
    m2Rows = len(m2)
    outputList = []
    
    if m1Cols != m2Rows:
        return None
    
    outputList = []
    for currRow in range(m1Rows):
        newCol = []
        for currCol in range(m2Cols):
            newColVal = 0
            for idx in range(m1Cols):
                newColVal = newColVal + m1[currRow][idx]*m2[idx][currCol]
                
            newCol.append(newColVal)
        outputList.append(newCol)
        
    return outputList
        

def statsTuple(a, b):
    
    
    
    if (not isinstance(a,np.ndarray)) or (not isinstance(a,np.ndarray)):
        a = np.array(a)
        b = np.array(b)
    
    # See Question 3b
    aSum = np.sum(a).item()
    aMean = np.mean(a).item()
    aMin = np.min(a).item()
    aMax = np.max(a).item()
    
    bSum = np.sum(b).item()
    bMean = np.mean(b).item()
    bMin = np.min(b).item()
    bMax = np.max(b).item()
    
    try:
        pearsonRVal = round(scipy.stats.pearsonr(a,b).statistic.item(),2)
        spearmanRVal = round(scipy.stats.spearmanr(a,b).statistic.item(),2)
    except:
        return None
    
    
    return (aSum, aMean, aMin, aMax, bSum, bMean, bMin, bMax,pearsonRVal,spearmanRVal)
    

def pandas_func(fileName):
    # See Question 3c
    arrayData = pd.read_table(fileName)
    
    listOfMeans = []
    listOfColNames = []
    for currTable in arrayData:
        try:
            listOfMeans.append(round(arrayData[currTable].mean().item(),2))
        except:
            listOfColNames.append(currTable)
   
    return [listOfMeans, listOfColNames]
