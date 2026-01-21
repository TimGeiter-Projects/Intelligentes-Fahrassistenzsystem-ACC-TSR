#############################################################
## Lateral and longitudinal control of the EGO-vehicle with
## TCP/IP interface.
##
## For details on the used DPUs see the documentation as
## referred to in the subsequent comments.
##
## Important remarks:
## 
## 1. Actively controlling the steering wheel with the latral
##    controller requires an appropriate steering actuator,
##    (e.g. SENSO Wheel SD-LC with firmware for position
##    control).
## 2. The longitudinal control requires the vehicle dynamics
##    simulation DPUmstVeda. Please make shure that the file
##    SILAB/lib/configurations/System/SYSVeda.inc has the following
##    content:
##
##    include system/DPUmstVeda.inc
##    ~MSTVeda.ConfigPath = "MSTVedaAutoPar.BMW/";
##    

#############################################################
## Interface for lateral and longitudinal controllers.



DPUInterface Automation
{
	Computer = {ASS};
	Index = 0;
	TreeviewGroup = "Automation";
	Interface_Postfix = "_Automation";
	VARSet = 
	{
		Activate,				# Flag [0/1]
		vTarget,				# [m/s]
		TDistTarget,			# [s]
		LaneChange_Left,		# Trigger [0/1]
		LaneChange_Right,		# Trigger [0/1]
		LaneChange_Abort,		# Trigger [0/1]
		LaneChange_Progress,	# Value [0.0 ... 1.0]
		LaneChange_State		# Enum 
	};
	
	vTarget = 13.88; # 50 km/h
	#vTarget = 19.44; # 70 km/h
	#vTarget = 27.78; # 100 km/h
	
	TDistTarget = 1.5;
	Activate = 1; # Automation direkt starten
};

Connections = 
{
	# activate DVControl
	Automation.Activate -> DVControl.Activate,
	# activate MacAdamsLAC
	Automation.Activate -> MacAdamLAC.Activate,
	# SENSO Wheel: enable position control mode
	Automation.Activate -> ~Wheel.EnableWheelPositionControl,
	# control signals
	Automation.LaneChange_Left -> MacAdamLAC.LaneChange_Left,
	Automation.LaneChange_Right -> MacAdamLAC.LaneChange_Right,
	Automation.LaneChange_Abort -> MacAdamLAC.LaneChange_Abort,
	Automation.vTarget <-> DVControl.vTarget,
	Automation.TDistTarget -> DVControl.TDistTarget,
	# status signals
	MacAdamLAC.LaneChange_Progress -> Automation.LaneChange_Progress,
	MacAdamLAC.LaneChange_State -> Automation.LaneChange_State
};


#############################################################
## Longitudinal control
## Sensor: DVTRFDataFull and AccSGSensor
## Distance/velocity control: DVControl
## Acceleration control: AXControl
## For details see respective documentation of the DPUs

DPUDVControl DVControl
{
	Computer = {ASS};
	Index = 61;
	TreeviewGroup = "Automation";
	vTarget = 13.89; # velocity 13.89 m/s
	TDistTarget = 1.5; # Distance to front vehicle 1.5s
	dMin = 10.0; # Minimal distance to front vehicle 10m};
};

DPUAxControlLUT AxControl
{
	Computer = {ASS};
	Index = 203;
	TreeviewGroup = "Automation";
	LUTAccel = "mstVedaAutoPar.BMW/Accel_BMW5.lut";
	LUTDecel = "mstVedaAutoPar.BMW/Decel_BMW5.lut";
};

DPUTRFDataFull DVTRFDataFull
{
	Computer = {TRF};
	Index = 50;
	TreeviewGroup = "Automation";
};

DPUAccSGSensor AccSGSensor
{
	Computer = {VDYN};
	Index = 55;
	TreeviewGroup = "Automation";
};

Connections =
{
	# => Sensor
	VDyn.X <-> AccSGSensor.x,
	VDyn.Y <-> AccSGSensor.y,
	VDyn.v <-> AccSGSensor.v,
	VDyn.yaw <-> AccSGSensor.yaw,
	DVTRFDataFull.vSameAheadNext <-> AccSGSensor.SameAheadNextV,
	DVTRFDataFull.XSameAheadNext <-> AccSGSensor.SameAheadNextX,
	DVTRFDataFull.YSameAheadNext <-> AccSGSensor.SameAheadNextY,
	DVTRFDataFull.yawSameAheadNext <-> AccSGSensor.SameAheadNextYaw,
	DVTRFDataFull.vTowardsAheadNext <-> AccSGSensor.TowardsAheadNextV,
	DVTRFDataFull.XTowardsAheadNext <-> AccSGSensor.TowardsAheadNextX,
	DVTRFDataFull.YTowardsAheadNext <-> AccSGSensor.TowardsAheadNextY,
	DVTRFDataFull.yawTowardsAheadNext <-> AccSGSensor.TowardsAheadNextYaw,
	DVTRFDataFull.vSameAheadNextRight <-> AccSGSensor.SameAheadNextRightV,
	DVTRFDataFull.XSameAheadNextRight <-> AccSGSensor.SameAheadNextRightX,
	DVTRFDataFull.YSameAheadNextRight <-> AccSGSensor.SameAheadNextRightY,
	DVTRFDataFull.yawSameAheadNextRight <-> AccSGSensor.SameAheadNextRightYaw,
	DVTRFDataFull.vTowardsAheadNextRight <-> AccSGSensor.TowardsAheadNextRightV,
	DVTRFDataFull.XTowardsAheadNextRight <-> AccSGSensor.TowardsAheadNextRightX,
	DVTRFDataFull.YTowardsAheadNextRight <-> AccSGSensor.TowardsAheadNextRightY,
	DVTRFDataFull.yawTowardsAheadNextRight <-> AccSGSensor.TowardsAheadNextRightYaw,
	DVTRFDataFull.vSameAheadNextLeft <-> AccSGSensor.SameAheadNextLeftV,
	DVTRFDataFull.XSameAheadNextLeft <-> AccSGSensor.SameAheadNextLeftX,
	DVTRFDataFull.YSameAheadNextLeft <-> AccSGSensor.SameAheadNextLeftY,
	DVTRFDataFull.yawSameAheadNextLeft <-> AccSGSensor.SameAheadNextLeftYaw,
	DVTRFDataFull.vTowardsAheadNextLeft <-> AccSGSensor.TowardsAheadNextLeftV,
	DVTRFDataFull.XTowardsAheadNextLeft <-> AccSGSensor.TowardsAheadNextLeftX,
	DVTRFDataFull.YTowardsAheadNextLeft <-> AccSGSensor.TowardsAheadNextLeftY,
	DVTRFDataFull.yawTowardsAheadNextLeft <-> AccSGSensor.TowardsAheadNextLeftYaw,
	DVTRFDataFull.vSameBehindNext <-> AccSGSensor.SameBehindNextV,
	DVTRFDataFull.XSameBehindNext <-> AccSGSensor.SameBehindNextX,
	DVTRFDataFull.YSameBehindNext <-> AccSGSensor.SameBehindNextY,
	DVTRFDataFull.yawSameBehindNext <-> AccSGSensor.SameBehindNextYaw,
	DVTRFDataFull.vTowardsBehindNext <-> AccSGSensor.TowardsBehindNextV,
	DVTRFDataFull.XTowardsBehindNext <-> AccSGSensor.TowardsBehindNextX,
	DVTRFDataFull.YTowardsBehindNext <-> AccSGSensor.TowardsBehindNextY,
	DVTRFDataFull.yawTowardsBehindNext <-> AccSGSensor.TowardsBehindNextYaw,
	DVTRFDataFull.vSameBehindNextRight <-> AccSGSensor.SameBehindNextRightV,
	DVTRFDataFull.XSameBehindNextRight <-> AccSGSensor.SameBehindNextRightX,
	DVTRFDataFull.YSameBehindNextRight <-> AccSGSensor.SameBehindNextRightY,
	DVTRFDataFull.yawSameBehindNextRight <-> AccSGSensor.SameBehindNextRightYaw,
	DVTRFDataFull.vTowardsBehindNextRight <-> AccSGSensor.TowardsBehindNextRightV,
	DVTRFDataFull.XTowardsBehindNextRight <-> AccSGSensor.TowardsBehindNextRightX,
	DVTRFDataFull.YTowardsBehindNextRight <-> AccSGSensor.TowardsBehindNextRightY,
	DVTRFDataFull.yawTowardsBehindNextRight <-> AccSGSensor.TowardsBehindNextRightYaw,
	DVTRFDataFull.vSameBehindNextLeft <-> AccSGSensor.SameBehindNextLeftV,
	DVTRFDataFull.XSameBehindNextLeft <-> AccSGSensor.SameBehindNextLeftX,
	DVTRFDataFull.YSameBehindNextLeft <-> AccSGSensor.SameBehindNextLeftY,
	DVTRFDataFull.yawSameBehindNextLeft <-> AccSGSensor.SameBehindNextLeftYaw,
	DVTRFDataFull.vTowardsBehindNextLeft <-> AccSGSensor.TowardsBehindNextLeftV,
	DVTRFDataFull.XTowardsBehindNextLeft <-> AccSGSensor.TowardsBehindNextLeftX,
	DVTRFDataFull.YTowardsBehindNextLeft <-> AccSGSensor.TowardsBehindNextLeftY,
	DVTRFDataFull.yawTowardsBehindNextLeft <-> AccSGSensor.TowardsBehindNextLeftYaw,
	DVTRFDataFull.vSameAheadScnd <-> AccSGSensor.SameAheadScndV,
	DVTRFDataFull.XSameAheadScnd <-> AccSGSensor.SameAheadScndX,
	DVTRFDataFull.YSameAheadScnd <-> AccSGSensor.SameAheadScndY,
	DVTRFDataFull.yawSameAheadScnd <-> AccSGSensor.SameAheadScndYaw,
	DVTRFDataFull.vTowardsAheadScnd <-> AccSGSensor.TowardsAheadScndV,
	DVTRFDataFull.XTowardsAheadScnd <-> AccSGSensor.TowardsAheadScndX,
	DVTRFDataFull.YTowardsAheadScnd <-> AccSGSensor.TowardsAheadScndY,
	DVTRFDataFull.yawTowardsAheadScnd <-> AccSGSensor.TowardsAheadScndYaw,
	DVTRFDataFull.vSameAheadScndRight <-> AccSGSensor.SameAheadScndRightV,
	DVTRFDataFull.XSameAheadScndRight <-> AccSGSensor.SameAheadScndRightX,
	DVTRFDataFull.YSameAheadScndRight <-> AccSGSensor.SameAheadScndRightY,
	DVTRFDataFull.yawSameAheadScndRight <-> AccSGSensor.SameAheadScndRightYaw,
	DVTRFDataFull.vTowardsAheadScndRight <-> AccSGSensor.TowardsAheadScndRightV,
	DVTRFDataFull.XTowardsAheadScndRight <-> AccSGSensor.TowardsAheadScndRightX,
	DVTRFDataFull.YTowardsAheadScndRight <-> AccSGSensor.TowardsAheadScndRightY,
	DVTRFDataFull.yawTowardsAheadScndRight <-> AccSGSensor.TowardsAheadScndRightYaw,
	DVTRFDataFull.vSameAheadScndLeft <-> AccSGSensor.SameAheadScndLeftV,
	DVTRFDataFull.XSameAheadScndLeft <-> AccSGSensor.SameAheadScndLeftX,
	DVTRFDataFull.YSameAheadScndLeft <-> AccSGSensor.SameAheadScndLeftY,
	DVTRFDataFull.yawSameAheadScndLeft <-> AccSGSensor.SameAheadScndLeftYaw,
	DVTRFDataFull.vTowardsAheadScndLeft <-> AccSGSensor.TowardsAheadScndLeftV,
	DVTRFDataFull.XTowardsAheadScndLeft <-> AccSGSensor.TowardsAheadScndLeftX,
	DVTRFDataFull.YTowardsAheadScndLeft <-> AccSGSensor.TowardsAheadScndLeftY,
	DVTRFDataFull.yawTowardsAheadScndLeft <-> AccSGSensor.TowardsAheadScndLeftYaw,
	DVTRFDataFull.vSameBehindScnd <-> AccSGSensor.SameBehindScndV,
	DVTRFDataFull.XSameBehindScnd <-> AccSGSensor.SameBehindScndX,
	DVTRFDataFull.YSameBehindScnd <-> AccSGSensor.SameBehindScndY,
	DVTRFDataFull.yawSameBehindScnd <-> AccSGSensor.SameBehindScndYaw,
	DVTRFDataFull.vTowardsBehindScnd <-> AccSGSensor.TowardsBehindScndV,
	DVTRFDataFull.XTowardsBehindScnd <-> AccSGSensor.TowardsBehindScndX,
	DVTRFDataFull.YTowardsBehindScnd <-> AccSGSensor.TowardsBehindScndY,
	DVTRFDataFull.yawTowardsBehindScnd <-> AccSGSensor.TowardsBehindScndYaw,
	DVTRFDataFull.vSameBehindScndRight <-> AccSGSensor.SameBehindScndRightV,
	DVTRFDataFull.XSameBehindScndRight <-> AccSGSensor.SameBehindScndRightX,
	DVTRFDataFull.YSameBehindScndRight <-> AccSGSensor.SameBehindScndRightY,
	DVTRFDataFull.yawSameBehindScndRight <-> AccSGSensor.SameBehindScndRightYaw,
	DVTRFDataFull.vTowardsBehindScndRight <-> AccSGSensor.TowardsBehindScndRightV,
	DVTRFDataFull.XTowardsBehindScndRight <-> AccSGSensor.TowardsBehindScndRightX,
	DVTRFDataFull.YTowardsBehindScndRight <-> AccSGSensor.TowardsBehindScndRightY,
	DVTRFDataFull.yawTowardsBehindScndRight <-> AccSGSensor.TowardsBehindScndRightYaw,
	DVTRFDataFull.vSameBehindScndLeft <-> AccSGSensor.SameBehindScndLeftV,
	DVTRFDataFull.XSameBehindScndLeft <-> AccSGSensor.SameBehindScndLeftX,
	DVTRFDataFull.YSameBehindScndLeft <-> AccSGSensor.SameBehindScndLeftY,
	DVTRFDataFull.yawSameBehindScndLeft <-> AccSGSensor.SameBehindScndLeftYaw,
	DVTRFDataFull.vTowardsBehindScndLeft <-> AccSGSensor.TowardsBehindScndLeftV,
	DVTRFDataFull.XTowardsBehindScndLeft <-> AccSGSensor.TowardsBehindScndLeftX,
	DVTRFDataFull.YTowardsBehindScndLeft <-> AccSGSensor.TowardsBehindScndLeftY,
	DVTRFDataFull.yawTowardsBehindScndLeft <-> AccSGSensor.TowardsBehindScndLeftYaw,
	SCN.LaneWidth <-> AccSGSensor.LaneWidth,
	SCN.LateralDistance <-> AccSGSensor.LateralDistance,
	SCN.CurrentNodeIsArea2 <-> AccSGSensor.EgoVehicleOnArea,

	# => DVControl
	VDyn.v <-> DVControl.v,
	AccSGSensor.NearestD -> DVControl.dTO,
	AccSGSensor.NearestV -> DVControl.vTO,
	
	# => AxControl
	Mockup.AcceleratorPedal <-> AxControl.GasPedalIn,
	Mockup.BrakePedal <-> AxControl.BrakeIn,
	DVControl.ActivateAxControl <-> AxControl.Activate,
	DVControl.axTarget <-> AxControl.axTarget,
	VDyn.v <-> AxControl.v,

	# => Vehicle dynamics
	AxControl.GasPedalOut <-> VDyn.AcceleratorPedal,
	AxControl.BrakeOut <-> VDyn.BrakePedal
};

#############################################################
## Lateral control
## Sensor and controller: MacAdamLAC
## For details see documentation of the DPU
DPUATBMacAdamLAC MacAdamLAC
{
	Computer = {ASS};
	Index = 51;
	TreeviewGroup = "Automation";
#	lf = 1.021;
#	lr = 1.556;
#	m = 1.383;
#	Iz = 1217.101200;
};             

Connections =
{	# => MacAdamLAC 
	VDyn.X -> MacAdamLAC.X,
	VDyn.Y -> MacAdamLAC.Y,
	VDyn.yaw -> MacAdamLAC.yaw,
	VDyn.vyaw -> MacAdamLAC.vyaw,
	VDyn.v -> MacAdamLAC.v,
	Mockup.SteeringWheel -> MacAdamLAC.SteeringWheelIn,
	# => Mockup
	MacAdamLAC.SteeringWheelOut -> ~E2MCRT.MOK_ControlPosition,
	Automation.Activate -> ~E2MCRT.MOK_EnableControlPosition
	
	,MacAdamLAC.SteeringWheelOut -> VDyn.SteeringWheel
};