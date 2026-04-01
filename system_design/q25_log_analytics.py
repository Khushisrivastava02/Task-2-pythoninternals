# Q25: High-throughput log analytics system
from collections import defaultdict

class LogAnalytics:
    def __init__(self):
        self.logs = defaultdict(int)

    def add_log(self, event):
        self.logs[event] += 1

    def report(self):
        return dict(self.logs)

analytics = LogAnalytics()
analytics.add_log("error")
analytics.add_log("error")
analytics.add_log("info")
print(analytics.report())