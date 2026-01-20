DPUSocket Socket {
	Computer = {ASS};
	Index = 200;
	Family = "HSTrier";
	TreeviewGroup = "HSTrier";

	Socket_IsTCPIP = true;
	Socket_IsServer = true;
	Socket_IP = "127.0.0.1";
	SOCKET_PortSend = "8081";
	Socket_PortReceive = "8081";
	BigEndian = True;

	SendDefinition = ((v_kmh, float));
	ReceiveDefinition = ((Automation.Activate, byte), (Automation.vTarget, float));
};

Connections = {
	Socket.active -> byte,
	Socket.v_target -> float,
	VDyn.v_kmh -> Socket.v_kmh
};
