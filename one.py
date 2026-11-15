class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, value):
        # Check for Overflow
        if (self.rear + 1) % self.size == self.front:
            print(f"Queue Overflow! Cannot insert {value}")
            return
        
        # If queue is initially empty
        if self.front == -1:
            self.front = 0
            
        # Move rear circularly and insert
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value
        print(f"Inserted: {value}")

    def dequeue(self):
        # Check for Underflow
        if self.front == -1:
            print("Queue Underflow! Queue is empty.")
            return None
            
        removed_value = self.queue[self.front]
        self.queue[self.front] = None  # Clear the slot
        
        # If only one element was left, reset pointers
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            # Move front circularly
            self.front = (self.front + 1) % self.size
            
        print(f"Deleted: {removed_value}")
        return removed_value

    def display(self):
        if self.front == -1:
            print("Queue is empty.")
            return
            
        elements = []
        i = self.front
        while True:
            elements.append(str(self.queue[i]))
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print("Circular Queue:", " -> ".join(elements))

cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)  # Queue is now full
cq.display()

cq.dequeue()    # Frees index 0
cq.dequeue()    # Frees index 1

cq.enqueue(60)  # Wraps around to index 0
cq.display()