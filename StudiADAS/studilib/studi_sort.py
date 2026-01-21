import scipy


class SortConfig:
    iou_min = 0.8 # Minimum sameness required to associate two trackers
    t_lost = 2 # Number of frames without detection until tracker is deleted 


def trace(name, *values):
    if True:
        print("[TRACE] ", name, ": ", sep="", end="")
        print(*values)


# Calculates iou of two tracks
def calc_iou(track_a, track_b):
    aabb_a = track_a.to_aabb()
    aabb_b = track_b.to_aabb()
    #trace("aabb_a/b", aabb_a, aabb_b)
    inter = aabb_a.intersection_area(aabb_b)
    union = aabb_a.union_area(aabb_b)
    #trace("inter, union", inter, union)
    iou = inter / union
    #trace("iou", iou)  
    return iou


# Calculates the adjacency matrix
# Each row belongs to an detection.
# It contains the IOUs in regard to each projected tracker.  
def calc_adjacency_matrix(trackers_projected, trackers_detected):
    adjacency_matrix = []
    for i, track_proj in enumerate(trackers_detected):
        adjacency_matrix.append([])
        for track_detect in trackers_projected:
            adjacency_matrix[i].append(calc_iou(track_proj, track_detect))
    return adjacency_matrix


# Axis-Aligned Bounding Box
class SortAABB:
    def __init__(self, x0, y0, x1, y1):
        self.x0 = x0
        self.y0 = y0
        self.x1 = x1
        self.y1 = y1

    # Calculates the area of an AABB
    def area(self):
        return (self.x1 - self.x0) * (self.y1 - self.y0)

    # Calculate intersection AABB c from two AABBs a and b
    def intersection(self, other):
        x0 = max(self.x0, other.x0)
        y0 = max(self.y0, other.y0)
        x1 = min(self.x1, other.x1)
        y1 = min(self.y1, other.y1)
        if x1 < x0 or y1 < y0:
            return SortAABB(0, 0, 0, 0)
        return SortAABB(x0, y0, x1, y1)
    
    # Calculates the intersection area of two AABBs
    def intersection_area(self, other):
        return self.intersection(other).area()
    
    # Calculates the union area
    def union_area(self, other):
        # |A union B| = |A| + |B| - |A intersect B|
        return self.area() + other.area() - self.intersection_area(other)


class SortTracker:
    # Static id counter
    next_id = 0

    def __init__(self, u=0, v=0, s=0, r=0, d_u=0, d_v=0, d_s=0):
        self.id = SortTracker.next_id
        self.last_index = 0
        SortTracker.next_id += 1
        self.u = u
        self.v = v
        self.s = s
        self.r = r
        self.d_u = d_u
        self.d_v = d_v
        self.d_s = d_s
        self.frame_since_update = 0
        self.heat = 0

    #Create new Tracker from YOLO detection
    def from_detection(index, detect):
        tracker = SortTracker()
        u,v,w,h = detect.xyxy
        tracker.last_index = index
        tracker.u = u
        tracker.v = v
        tracker.s = h
        tracker.r = w / h
        tracker.d_u = 0
        tracker.d_v = 0
        tracker.d_s = 0
        return tracker
    
    # Projects the track 1 frame into the future
    def proj(self) -> 'SortTracker':
        d_T = 1.0 / 60.0 # 1 Frame at 60 FPS

        tracker = SortTracker()
        tracker.u = self.u + self.d_u * d_T
        tracker.v = self.v + self.d_v * d_T
        tracker.s = self.s + self.d_s * d_T
        tracker.r = self.r
        tracker.d_u = self.d_u
        tracker.d_v = self.d_v
        tracker.d_s = self.d_s
        return tracker

    def age(self):
        self.frame_since_update += 1

    def update(self, other):
        self.last_index = other.last_index
        self.u = other.u
        self.v = other.v
        self.s = other.s
        self.r = other.r
        self.d_u = other.d_u
        self.d_v = other.d_v
        self.d_s = other.d_s
        self.frame_since_update = 0
        self.heat += 1

    # Calculates the current bounding box of an track
    def to_aabb(self):
        x = self.u
        y = self.v
        w = self.s * self.r
        h = self.s
        return SortAABB(
            x0= x,
            y0= y,
            x1= x + w,
            y1= y + h
        )
    
    def is_fresh(self):
        return self.frame_since_update < 1
    
    def is_expired(self):
        return self.frame_since_update > SortConfig.t_lost
    
    def get_last_index(self):
        return self.last_index

    def __str__(self):
        return f"SortTracker(u={self.u}, v={self.v}, s={self.s}, r={self.r}, d_u={self.d_u}, d_v={self.d_v}, d_s={self.d_s})"

    def __repr__(self):
        return self.__str__()


def associate(projected_trackers, detection_trackers):

    # Alle Detections neu ?
    if len(projected_trackers) == 0:
        return [], list(range(len(detection_trackers)))

    # Keine Detections ?
    if len(detection_trackers) == 0:
        return [], []

        
    iou_matrix = calc_adjacency_matrix(projected_trackers, detection_trackers)

    # SciPy aufräumen
    if len(iou_matrix) == 0 or len(iou_matrix[0]) == 0:
        return [], list(range(len(detection_trackers)))
    
    row_ind, col_ind = scipy.optimize.linear_sum_assignment(iou_matrix, maximize=True)

    # Find detections without similar existing trackers
    unmatched_detections = []
    for i, detected_tracker in enumerate(detection_trackers):
        if i not in row_ind:
            unmatched_detections.append(i)

    matches = []
    for row, col in zip(row_ind, col_ind):
        if iou_matrix[row][col] <= SortConfig.iou_min:
            unmatched_detections.append(row)
        else:
            matches.append((row, col))
        
    return matches, unmatched_detections


class Sort:
    def __init__(self):
        self.trackers = []

    def update(self, detections):

        # Create preliminary trackers for detections
        trackers_detected = []
        for i, detect in enumerate(detections):
            track_new = SortTracker.from_detection(i, detect)
            trackers_detected.append(track_new)

        # Estimate tracker 1 frame into the future
        trackers_projected = [ t.proj() for t in self.trackers ]

        # Age all existing trackers
        for tracker in self.trackers:
            tracker.age()

        # Figure which detections match und which are new or just different
        matches, unmatched_detections = associate(trackers_projected, trackers_detected)

        # Update trackers
        for m_0, m_1 in matches:
            self.trackers[m_1].update(trackers_detected[m_0])

        # Create new trackers
        for i in unmatched_detections:
            self.trackers.append(trackers_detected[i])

        # Sort tracker by last detection id to keep the order of the input 
        self.trackers.sort(key=SortTracker.get_last_index)
        
        # Find expired trackers
        # to_be_deleted = filter(SortTracker.is_expired, self.trackers)

        # Removed said expired trackers 
        # for t in to_be_deleted:
        #     self.trackers.remove(t)

        # Statt löschen die Liste neu aufbauen
        self.trackers = [t for t in self.trackers if not t.is_expired()]
        
        object_permanence = []
        for tracker in self.trackers:
            if tracker.is_fresh():
                object_permanence.append(tracker.id)

        return object_permanence


class MockDetection:
    def __init__(self, x, y, w, h):
        self.xyxy = (x, y, w, h)


if __name__ == "__main__":
    sort = Sort()
    for i in range(100):
        print(sort.update([
            MockDetection(10, 10, 10, 10),
            MockDetection(30, 30, 10, 10),
            MockDetection(60, 60, 10, 10),
        ]))
        print(sort.update([
            MockDetection(30, 30, 10, 10),
            MockDetection(9.5, 9.5, 10, 10),
            MockDetection(80, 80, 10, 10),
        ]))
        print(sort.update([
            MockDetection(30, 30, 10, 10),
            MockDetection(9.5, 9.5, 10, 10),
            MockDetection(80, 80, 10, 10),
        ]))
        print(sort.update([
            MockDetection(30, 30, 10, 10),
            MockDetection(9.5, 9.5, 10, 10),
            MockDetection(80, 80, 10, 10),
        ]))

    # print(aabb_area((4, 6, 4, 8)))
    # print(intersection_aabb((1, 3, 1, 4), (2, 4, 2, 5)))
    # print(intersection_area((1, 3, 1, 4), (2, 4, 2, 5)))
    
    # row_ind, col_ind = scipy.optimize.linear_sum_assignment([
    #     [1, 4, 5, 10],
    #     [0, 7, 0, 10],
    # ], maximize=True) 

    # print(row_ind)
    # print(col_ind)