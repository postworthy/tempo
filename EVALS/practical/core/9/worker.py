class Worker:
    def __init__(self):
        self.done = set()

    def handle(self, job, emit):
        if job in self.done:
            return
        emit(job)
        self.done.add(job)
