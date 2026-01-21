class SortMock:
	def __init__(self):
		self.last_id = 0

	# Update the internal state of SORT
	# Give SORT some detection and it returns back the ids.
	# Two detections labeled 3 are most likely the same object.
	# This mock returns a unique id for each dectection
	def update(self, detections):
		n = len(detections)
		start = self.last_id
		self.last_id += n
		end = self.last_id
		ids = list(range(start, end))
		return ids
	
if __name__ == "__main__":
	sort_mock = SortMock()
	print(sort_mock.update([(),(),()])) # [1,2,3]
	print(sort_mock.update([(),(),()])) # [4,5,6]
	print(sort_mock.update([(),(),()])) # [7,8,9]