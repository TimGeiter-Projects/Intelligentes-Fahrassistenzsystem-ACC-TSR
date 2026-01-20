
	CourseType Autobahn
	{
		ve = 150.0;

        Shoulder = {2.0, 1.4, -0.7, Shoulder1};
        #Overlay = {TarNew2, 1}; # TarOld2

		LaneInfos =
		{
			(0, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(1, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(2, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(3, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(4, 3.0, 0.0, Towards, Grass1, 1.0, 0.0, {(None, 0.0)} ),
			(5, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(6, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(7, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(8, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } )
		};

		LaneTransitions =
		{
			(0, 0,
				{
					(Reflectionposts, 0.6, 1.0, Towards, 50.0, 0.0),
					(Line, 0.175, 0.15, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			(0, 1,
				{
					(Line, 0.0, 0.3, Towards, 1.0, 0.0)
				}
			),
			(1, 2,
				{
					(Line, 0.0, 0.15, Towards, 6.0, 12.0)
				}
			),
			(2, 3,
				{
					(Line, 0.0, 0.15, Towards, 6.0, 12.0)
				}
			),
			(3, 4,
				{
					(Line, -0.3, 0.3, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			(4, 5,
				{
					(Line, 0.3, 0.3, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			),
			(5, 6,
				{
					(Line, 0.0, 0.15, Onwards, 6.0, 12.0)
				}
			),
			(6, 7,
				{
					(Line, 0.0, 0.15, Onwards, 6.0, 12.0)
				}
			),
			(7, 8,
				{
					(Line, 0.0, 0.3, Onwards, 1.0, 0.0)
				}
			),
			(8, 8,
				{
					(Reflectionposts, -0.6, 1.0, Onwards, 50.0, 0.0),
					(Line, -0.175, 0.15, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			)
		};
	};

	
	
	CourseType Autobahn_ohne_Markierung
	{
		ve = 150.0;

        Shoulder = {2.0, 1.4, -0.7, Shoulder1};
        #Overlay = {TarOld2, 1};

		LaneInfos =
		{
			(0, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(1, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(2, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(3, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(4, 3.0, 0.0, Towards, Grass1, 1.0, 0.0, {(None, 0.0)} ),
			(5, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(6, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(7, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(8, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } )
		};

		LaneTransitions =
		{
			(0, 0,
				{
					(Reflectionposts, 0.6, 1.0, Towards, 50.0, 0.0),
					(Line, 0.175, 0.15, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			(0, 1,
				{
					(Line, 0.0, 0.3, Towards, 1.0, 0.0)
				}
			),
			(3, 4,
				{
					(Line, -0.3, 0.3, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			(4, 5,
				{
					(Line, 0.3, 0.01, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			),
			(7, 8,
				{
					(Line, 0.0, 0.01, Onwards, 1.0, 0.0)
				}
			),
			(8, 8,
				{
					(Reflectionposts, -0.6, 1.0, Onwards, 50.0, 0.0),
					(Line, -0.175, 0.15, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			)
		};
	};

	
	
	
	CourseType Autobahn_5spurig
	{
		ve = 150.0;

        Shoulder = {2.0, 1.4, -0.7, Shoulder1};
        #Overlay = {TarOld2, 1};

		LaneInfos =
		{
			(0, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(1, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(2, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(3, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(4, 3.75, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(5, 3.0, 0.0, Towards, Grass1, 1.0, 0.0, {(None, 0.0)} ),
			(6, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(7, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(8, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(9, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(10, 3.75, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } )
		};

		LaneTransitions =
		{
			(0, 0,
				{
					(Reflectionposts, 0.6, 1.0, Towards, 50.0, 0.0),
					(Line, 0.175, 0.15, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			(0, 1,
				{
					(Line, 0.0, 0.3, Towards, 1.0, 0.0)
				}
			),
			(1, 2,
				{
					(Line, 0.0, 0.15, Towards, 6.0, 12.0)
				}
			),
			(2, 3,
				{
					(Line, 0.0, 0.15, Towards, 6.0, 12.0)
				}
			),
			(3, 4,
				{
					(Line, 0.0, 0.15, Towards, 6.0, 12.0)
				}
			),
			
			(4, 5,
				{
					(Line, -0.3, 0.3, Towards, 1.0, 0.0),
					(Guardrail, 0.5, 1.0, Towards, 0.0, 0.0)
				}
			),
			
			(5, 6,
				{
					(Line, 0.3, 0.3, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			),
			(6, 7,
				{
					(Line, 0.0, 0.15, Onwards, 6.0, 12.0)
				}
			),
			(7, 8,
				{
					(Line, 0.0, 0.15, Onwards, 6.0, 12.0)
				}
			),
			(8, 9,
				{
					(Line, 0.0, 0.3, Onwards, 1.0, 0.0)
				}
			),
			
			(9, 10,
				{
					(Line, 0.0, 0.3, Onwards, 1.0, 0.0)
				}
			),
			
			(10, 10,
				{
					(Reflectionposts, -0.6, 1.0, Onwards, 50.0, 0.0),
					(Line, -0.175, 0.15, Onwards, 1.0, 0.0),
					(Guardrail, -0.5, 1.0, Onwards, 0.0, 0.0)
				}
			)
		};
	};
	
	CourseType Stadtring
		{
		ve = 50.0;

        Shoulder = {2.0, 1.4, -0.7, Shoulder1};
       # Overlay = {TarOld2, 1};

		LaneInfos =
		{
			(0, 2.5, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(1, 3.5, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(2, 3.5, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(3, 3.5, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(4, 3.5, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(5, 2.5, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } )
		};

		LaneTransitions =
		{
			(0, 0,
				{
					(Line, 0.175, 0.15, Towards, 1.0, 0.0)
				}
			),
			(0, 1,
				{
					(Line, 0.0, 0.3, Towards, 1.0, 0.0)
				}
			),
			(1, 2,
				{
					(Line, 0.0, 0.15, Towards, 3.0, 5.8)    #Fahrbahnmarkierung: 3m lang; 5.8m abstand
				}
			),
			(2, 3,
				{
					(Line, -0.3, 0.6, Towards, 1.0, 0.0)
				}
			),
			(3, 4,
				{
					(Line, 0.0, 0.15, Onwards, 3.0, 5.8)
				}
			),
			(4, 5,
				{
					(Line, 0.3, 0.3, Onwards, 1.0, 0.0)
				}
			)
		};
	};
	
	CourseType Landstrasse
	{
		ve = 100.0;
		# distanzgerade, distanzschräg (min 1.4 max 3), höhe (mind. -0.7), textur
	    Shoulder = {1.0, 1.4, -0.7, Shoulder1};
	    #Overlay = {TarOld2, 1};

		LaneInfos =
		{
			(0, 3.5, 0.0, Towards, Tar, 1.0, 0.0, { (None, 0.0) } ),
			(1, 3.5, 0.0, Onwards, Tar, 1.0, 0.0, { (None, 0.0) } )
		};

		LaneTransitions =
		{
			(0, 0,{
					(StoneBorderLeft, -0.68, 1.5, Towards, 8.0, 0),
					(Reflectionposts, -0.3, 1.0, Towards, 50.0, 0.0),
					(Line, 0.19, 0.12, Towards, 1.0, 0.0)
				}
			),
			(0, 1,
				{
					(Line, 0.0, 0.12, Towards, 4.0, 8.0)		#Breite, Länge und Abstand für andere Straßen außerort
				#	(Line, 0.0, 0.15, Towards, 6.0, 12.0)		#Breite, Länge und Abstand für Autobahn
				}
			),
			(1, 1,
				{
					(Reflectionposts, 0.3, 1.0, Onwards, 50.0, 0.0),
					(Line, -0.19, 0.12, Onwards, 1.0, 0.0),
					(StoneBorderRight, 0.68, 1.5, Towards, 8.0, 0)
				}
			)
		};
	};