from FaSiMoPython import SilabConnectionModule
from time import sleep

def printAndSleep(sec):
    print('sleep(' + str(sec) + ')')
    sleep(sec)

if __name__ == '__main__':
    # Information for packet pattern:
    # There are two types packets to be described. On packet, whi
    #
    # The packet pattern is a tuple of tuples. Each inner tuple represents exactly one field. Each field has to be described by three components:
    # 0: Name of the field (as an information for the user)
    # 1: Format character which describes, as what data type the data should be transmitted.
    #   format characters for method struct.unpack(...) are taken from:
    #   https://docs.python.org/3/library/struct.html#format-characters
    # 2: Length of the data type. The length has to fit with the given format character. (See 1; data length is described in the given link)
    # indexOfFieldName = 0
    # indexOfFormatCharacter = 1
    # indexOfDataLength = 2
    #
    #  Packets must be sent as whole
    packetSendPattern = (('desiredV', '<f', 4),('messageID', '<i', 4),)
    packetReceivePattern = (('lastReceivedMessageID', '<L', 4),('currentV', '<f', 4))
    # TODO: Angeben, dass beide Patterns definiert sein muessen; Patterns in Python muessen deckungsgleich mit Patterns in Silab-Config-Datei sein;
    #       Nochmal extra auf MessageID hinweisen;
    #       Angeben, wo Silab-Dateien liegen; insbesondere Config-Dateien
    #       Silab-Projektfolder auf git pushen oder auf StudIP hochladen
    #           ggf Beschreibung, wo Patterns zu finden sind und Beispiel für deckungsgleiche Patterndefinitionen angeben
    #
    #
    #

    sC = SilabConnectionModule.SilabConnection.getInstance(packetSendPattern, packetReceivePattern)
    
    while True:
        # printAndSleep(3)
        # sC.send(('desiredV','messageID',))
        # printAndSleep(5)
        sC.send(1)
        printAndSleep(5)
        sC.send(10)
        printAndSleep(2)
        sC.send(100)
        printAndSleep(5)

    # demonstration of receiving