# class must use singelton object
import multiprocessing
import threading
import socket
import struct
from time import sleep

"""
FaSiMo SiLab5 Network Module
:version: 1.1
:author: Jens Krause, Eileen Neumann
History:
Version 1.0 - Base Version
Version 1.1 - Bugfixes, Disabled Debug
"""
class SilabConnection:
    _lock = multiprocessing.Lock()
    _SilabConnection = None
    _objCounter = 0
    
    p1l = None
    p2l = None

    @staticmethod
    def getInstance(packetSendPattern, packetReceivePattern):
        SilabConnection._lock.acquire()
        if SilabConnection._SilabConnection == None:
            SilabConnection._SilabConnection = SilabConnection(packetSendPattern, packetReceivePattern)
        SilabConnection._lock.release()
        return SilabConnection._SilabConnection
    
    def __init__(self, packetSendPattern, packetReceivePattern):
        SilabConnection._objCounter += 1
        if SilabConnection._objCounter > 1:
            raise RuntimeError('Error. There must never be 2 or more instances!')
            sys.exit(1)
        t = threading.Thread(target=SilabConnection._createProcess, name='SilabConnection-thread', args=(packetSendPattern, packetReceivePattern))
        self.p1l = None
        self.p2l = None
        t.start()
    
    def set_pipes(self, p1, p2):
        self.p1l = p1
        self.p2l = p2

    def _createProcess(packetSendPattern, packetReceivePattern):
        sC = SilabConnection.getInstance(packetSendPattern, packetReceivePattern)
        (pipe1LeftSide, pipe1RightSide) = multiprocessing.Pipe()
        (pipe2LeftSide, pipe2RightSide) = multiprocessing.Pipe()
        sC.set_pipes(pipe1LeftSide, pipe2LeftSide)

        p = multiprocessing.Process(target=SilabConnection._createSilabConnectionTCP, name='SilabConnectionTCP-process', args=(pipe1RightSide, pipe2RightSide, packetSendPattern, packetReceivePattern))
        p.start()
        pipe1RightSide.close()
        pipe2RightSide.close()
        sC.receiveLoop()
        
    @staticmethod
    def _createSilabConnectionTCP(pipe1RightSide, pipe2RightSide, packetSendPattern, packetReceivePattern):
        r = SilabConnectionTCP(pipe1RightSide, pipe2RightSide, packetSendPattern, packetReceivePattern)
        r.receiveLoop()
            
    def receiveLoop(self):
        while True:
            recvObj = self.p2l.recv()
            # print('receiveLoop:', recvObj)
            sleep(0.1)
            
    def send(self, value):
        if self.p1l is not None:
            self.p1l.send(value)
            
            
class SilabConnectionTCP:
    # format characters for method struct.unpack(...) are taken from:
    # https://docs.python.org/3/library/struct.html#format-characters
    # packetReceivePattern = (('field 1', '<L', 4),('field 2', '<f', 4),)
    indexOfFieldName = 0
    indexOfFormatCharacter = 1
    indexOfDataLength = 2

    def __init__(self, pipe1RightSide, pipe2RightSide, packetSendPattern, packetReceivePattern):
        self.messageID = 0
        self.pipe1RightSide = pipe1RightSide
        self.pipe2RightSide = pipe2RightSide
        self.packetReceivePattern = packetReceivePattern
        
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.s.connect(('127.0.0.1', 19845))
        
        t = threading.Thread(target=self._sendLoop, name='SilabConnectionTCP-send-thread', args=())
        t.start()
        
    def receiveLoop(self):
        numOfBytesPerPacket = sum([i[self.indexOfDataLength] for i in self.packetReceivePattern])
        # print(numOfBytesPerPacket)
    
        numOfBytesReceivedTotal = 0
        numOfBytesReadTotal = 0
        
        while True:
            recvObj = self.s.recv(1024)
            numOfBytesReceivedCurrent = len(recvObj)
            numOfBytesReceivedTotal += numOfBytesReceivedCurrent
            # print('numOfBytesReceivedCurrent:', numOfBytesReceivedCurrent)
            # print('numOfBytesReceivedTotal:', numOfBytesReceivedTotal)
            # print('numOfBytesReadTotal:', numOfBytesReadTotal)
            
            numOfBytesReadCurrent = 0
            while(numOfBytesReadCurrent + numOfBytesPerPacket <= numOfBytesReceivedCurrent):  # Es koennen weitere numOfBytesPerPacket Bytes am Stueck gelesen werden
                for i in range(len(self.packetReceivePattern)):
                    field = self.packetReceivePattern[i]
                    fC = field[self.indexOfFormatCharacter] # formatCharacter
                    dLen = field[self.indexOfDataLength] # length of Data Type
                    # print(field)
                    value = struct.unpack(fC, recvObj[numOfBytesReadCurrent:numOfBytesReadCurrent+dLen])[0]
                    # print('value', value)
                    numOfBytesReadCurrent += dLen
                    self.pipe2RightSide.send((i,value,))
               
            numOfBytesReadTotal += numOfBytesReadCurrent    
    
    def _sendLoop(self):
        while True:
            # print(self.pipe1RightSide)
            recvObj = self.pipe1RightSide.recv()
            # print('to send:', recvObj)
            vDesiredBytes = struct.pack('<f', float(recvObj)) # little-endian
            # print(vDesiredBytes)
            self.s.sendall(vDesiredBytes)
            # print("send done")
            self.s.sendall(struct.pack('<i', int(self.messageID)))
            # print("message id done")
            self.messageID += 1