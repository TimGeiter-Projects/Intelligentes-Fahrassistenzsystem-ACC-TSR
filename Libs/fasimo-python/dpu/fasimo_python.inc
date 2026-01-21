DPUSocket Socket {
	Computer = {ASS};
	Index = 200;
	Family = "HSTrier";
	TreeviewGroup = "HSTrier";

	Socket_IsTCPIP = true;
	Socket_IsServer = true;
	Socket_IP = "localhost";
	SOCKET_PortSend = "9000";
	Socket_PortReceive = "9000";
	BigEndian = True;

	SendDefinition = ((v_kmh, float));
	ReceiveDefinition = ((vTarget, float));
};

Connections = {
	Socket.vTarget -> Automation.vTarget,
	VDyn.v_kmh -> Socket.v_kmh
};
