# KI-CPS-Safety Repository
Dies ist das unterstützende Repository für die Vorlesung "Safety KI basierter Cyberphysikalischer Systeme". Hier finden sie die für die Durchführung der Übung notwendigen Notebooks, sowie die FaSiMo-Python Library. Diese stellt ihnen Python-Funktionen zum Umgang mit dem Fahrsimulator bereit.

## Abhängigkeiten
Die für die Erfolgreiche Verwendung des Codes in diesem Repository benötigten Abhängigkeiten finden sie in der ```requirements.txt``` Datei. Diese können sie mit Hilfe von pip wie folgt installieren:  
```python3 -m pip install -r requirements.txt```  
Es bietet sich für die Entwicklung eine virtuelle Umgebung anzulegen.
Eine Graphikkarte kann verwendet werden um die Ausführung und Training der Netzwerke zu beschleunigen. Dies geht momentan leider nur mit NVIDIA Graphikkarten. Um dieses Feature zu nutzen müssen sie das NVIDIA-CUDA-Toolkit installieren.

## Ablaufplan
Möglicher Ablauf für das WS2025/26 (wird ggf. geändert):  
Insgesamt 13 Übungstermine

13.10.2025 Meilenstein 1 - Einrichten  
20.10.2025 Meilenstein 2 - Systemkonzept  
27.10.2025 Meilenstein 3 – Hazards und Risikoabschätzung  
01.12.2025 Meilenstein 4 – TSR Netzwerk  
15.12.2025 Meilenstein 5 – Implementierung Abgeschlossen  
05.01.2026 Meilenstein 6 – Testergebnisse  
05.01.2026 Meilenstein 7 – Abgabe Demonstrator  
12.01.2026 Meilenstein 8 – Demonstation am FaSiMo   
19.01.2024 Meilenstein 9 - Präsentation    

### 1. Einrichten  
Ziel dieses Meilensteins soll es sein, die für die Durchführung der Übung notwendige Entwicklungsumgebung einzurichten und zu testen. Dazu soll dieses Git-Repository geklont und die Notebooks ```Demo_TSR``` und ```Demo_YOLO``` erfolgreich ausgeführt werden.

### 2. Systemkonzeption
Im Verlauf der Übung soll ein ADAS (Advanced Driver Assistance System) entwickelt werden. Dieses System soll die ihnen und ihrem Team zugeordnete Funktion realisieren. Ziel dieses Meilensteins ist es, das System und sein Verhalten ausreichend zu spezifizieren. Dazu sollen folgende Ausarbeitungen angefertigt und formlos vorgestellt werden:

* Szenarien Beschreibung - Beschreiben sie durch kleine informelle User-Stories, wie das System vom Benutzer verwendet wird und wie es sich dabei verhält. Welche Aufgaben übernimmt ihr System und welche nicht?  

* Interaktion mit dem Menschen - Legen sie fest, wie ihr System mit dem Menschen interagiert. Beantworten sie insbesondere folgende Fragen: Wie und wann wird ihr System ein oder ausgeschaltet? Wie wird der System-Zustand erkenntlich gemacht? Greift ihr System direkt in das Fahrverhalten ein oder kommuniziert es mit dem Menschen? Wie sieht diese Kommunikation aus?  

* Operational Design Domain - Legen sie fest, in welcher Domäne ihr System verwendet wird. Kommt es in der Stadt oder nur auf der Autobahn zum Einsatz? Was passiert, wenn die Designdomäne verlassen wird?

* System Block-Bild - Zeigen sie die Komponenten ihres Systems auf. Arbeiten sie vor allem heraus, wie ihr System mit dem FaSiMo integriert wird (z.B. welche ihrer Komponenten mit den Kameras / Steuersystem interagieren).  

### 3. Hazards und Risikoabschätzung
In Klausel 6 der ISO-21448 wird die "Identification and evaluation of hazards", also die Erkennung und Bewertung möglicher Fehlerquellen angesprochen. Überlegen Sie sich dazu pro Person mindestens drei Szenarios, in denen es zu einem Fehler kommen kann und stellen sie diese Graphisch dar. Heben Sie dabei folgende Punkte hervor: Szenario, Hazardous Behaviour, Hazard, Hazardous Event, Harm und Risk. Bewerten Sie ihre Szenarien mithilfe von ASIL. Welche ihrer Szenarien sind die Risikobehafteten?

### 4. Netz zur Schilderkennung Trainieren (TSR)
Für diesen Meilenstein soll die KI, welche die Schilder klassifiziert, von ihnen trainiert und bewertet werden. Dazu dienen die Jupyter Notebooks ```TSR_Training``` und ```TSR_Test``` als Grundlage. Die genauen Aufgabenstellungen für diesen Meilenstein finden sie in diesen Notebooks. Gehen sie bei ihrer Entwicklung nach dem in der ISO-21448 beschriebenen Vorgehen vor. Achten Sie insbesondere auf die Trennung zwischen Training=(Training+Validierung) sowie Testdatensatz.

### 5. Implementierung
Ziel dieses Meilensteins ist die fertige Implementierung ihres Systems. Verwenden sie dazu die FaSiMo-Python Libary zur Interaktion mit dem Fahrsimulator sowie ihrem trainierten TSR-Netzwerks. Präsentieren sie eine einfache Durchfahrt ihres Systems auf einer Teststrecke. Dies kann auch noch fehlerbehaftet sein. Implementieren Sie nach diesem Meilenstein keine neuen Features mehr.

### 6. Test
Ziel dieses Meilensteins soll es sein, die korrekte Funktionsweise des Systems sicherzustellen. Das System soll sich so verhalten, wie von ihnen spezifiziert. Dazu können sie die in diesem Repository bereitgestellten Bilder und Videos sowie die statischen Fahrsimulatoren im Raum 001 verwenden. 

### 7. Abgabe und Review
Bis zu diesem Datum haben sie Zeit, an ihrem System zu arbeiten. Danach geben sie ihr System zum Review ab. Hier wird bewertet, ob ihr System zur Ausführung am FaSiMo geeignet ist.

### 8. Demonstration am FaSiMo  
An diesem Termin bekommen sie die Chance ihr System am FaSiMo vorzustellen und zu testen.  

### 9. Präsentation
In einer Präsentation von ca. 20 Minuten sollen sie ihre Arbeitsergebnisse vorstellen. Gehen Sie dabei auch auf Probleme und gefundene Fehler im System ein.
