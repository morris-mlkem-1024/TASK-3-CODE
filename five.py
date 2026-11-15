class LinearQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    # Operation 1: Enqueue (Insert element at the rear)
    def enqueue(self, item):
        # Check for Queue Overflow
        if self.rear == self.capacity - 1:
            print(f"Queue Overflow! Cannot enqueue {item}.")
            return
        
        # If inserting the very first element
        if self.front == -1:
            self.front = 0
            
        self.rear += 1
        self.queue[self.rear] = item
        print(f"Enqueued: {item}")

    # Operation 2: Dequeue (Remove element from the front)
    def dequeue(self):
        # Check for Queue Underflow
        if self.front == -1 or self.front > self.rear:
            print("Queue Underflow! The queue is empty.")
            return None
            
        removed_item = self.queue[self.front]
        self.queue[self.front] = None  # Clear slot
        self.front += 1
        
        # Reset pointers if the last element was just removed
        if self.front > self.rear:
            self.front = -1
            self.rear = -1
            
        print(f"Dequeued: {removed_item}")
        return removed_item

    # Display current elements
    def display(self):
        if self.front == -1:
            print("Queue is empty.")
            return
        print("Current Queue (Front -> Rear):", self.queue[self.front : self.rear + 1])


if __name__ == "__main__":
    q = LinearQueue(4)
    
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.display()
    
    q.dequeue()
    q.dequeue()
    q.display()
    
    q.enqueue(40)
    q.enqueue(50)  # Triggers Overflow because rear reached capacity - 1