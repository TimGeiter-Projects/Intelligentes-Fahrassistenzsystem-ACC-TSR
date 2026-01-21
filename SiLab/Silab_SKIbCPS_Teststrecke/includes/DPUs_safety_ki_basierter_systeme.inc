Pool a-Safety-KI-basierter-Systeme : Full
{
	Executable = true;
	include includes\AutomationCRT.inc
	
	DPUSocket MyTCPSocket
	{
		Computer = {ASS};
		Index = 99;
		Socket_IsTCPIP = true;
		Socket_IsServer = true;
		
		Socket_PortReceive = 19845;
		#Socket_PortSend = 19840;
		ReceiveDefinition = (
		#(desiredV, float, 0.000001),		# 4 bytes
		(desiredV, float, 1),
		(messageID, long, -1)	# 4 bytes
		);
		
		SendDefinition = (
		(lastReceivedMessageID, long),	# 4 bytes
		(currentV, float)				# 4 bytes
		);
		
		BigEndian = true;	# Bug in Silab: "true" leads to little-endian and "false" leads to big-endian
	};

	Connections = 
	{
		#AutomationControl.Out1 <-> Automation.vTarget
		
		VDyn.v -> MyTCPSocket.currentV,
		MyTCPSocket.messageID -> MyTCPSocket.lastReceivedMessageID,
		
		MyTCPSocket.desiredV -> Automation.vTarget
	};
};

includeif ext\includes\DFA.inc
