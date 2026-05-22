import random
import matplotlib.pyplot as plt

# -----------------------------
# SERVER CLASS
# -----------------------------

class Server:

    def __init__(self, name):
        self.name = name
        self.load = random.randint(10, 20)
        self.active = True

    def assign_task(self, task):
        self.load += task

    def remove_load(self, amount):
        self.load -= amount

        if self.load < 0:
            self.load = 0


# -----------------------------
# INITIAL SERVERS
# -----------------------------

servers = [
    Server("Server-1"),
    Server("Server-2"),
    Server("Server-3")
]

response_times = []
total_loads = []

THRESHOLD = 70
MAX_SERVERS = 5

# -----------------------------
# AUTO SCALE FUNCTION
# -----------------------------

def auto_scale():

    if len(servers) < MAX_SERVERS:

        new_server = Server(f"Server-{len(servers)+1}")

        servers.append(new_server)

        print(f"[AUTO SCALE] New VM Created: {new_server.name}")


# -----------------------------
# MAIN SIMULATION
# -----------------------------
for request in range(1, 21):
# for request in range(1, 11):

    task_load = random.randint(5, 20)

    active_servers = [s for s in servers if s.active]

    selected = min(active_servers, key=lambda s: s.load)

    selected.assign_task(task_load)

    print(f"\nRequest {request}")
    print(f"Task Load: {task_load}")
    print(f"Assigned To: {selected.name}")

    # -----------------------------
    # AI LOAD BALANCING
    # -----------------------------

    if selected.load > THRESHOLD:

        print(f"[WARNING] {selected.name} overloaded!")

        other_servers = [s for s in active_servers if s != selected]

        if other_servers:

            target = min(other_servers, key=lambda s: s.load)

            moved_load = selected.load // 2

            selected.remove_load(moved_load)

            target.assign_task(moved_load)

            print(f"[AI SHIFT] Load moved to {target.name}")

        else:

            auto_scale()

    # -----------------------------
    # AUTO SCALING
    # -----------------------------

    avg_load = sum(s.load for s in servers) / len(servers)

    if avg_load > 65:
        auto_scale()

    # -----------------------------
    # TASK PROCESSING
    # -----------------------------

    for s in servers:

        completed = random.randint(3, 10)

        s.remove_load(completed)

    # -----------------------------
    # ENERGY OPTIMIZATION
    # -----------------------------

    for s in servers:

        if s.load == 0:
            s.active = False

        else:
            s.active = True

    # -----------------------------
    # METRICS
    # -----------------------------

    avg_load = sum(s.load for s in servers) / len(servers)

    response = avg_load + random.randint(1, 5)

    total_loads.append(avg_load)

    response_times.append(response)

# -----------------------------
# FINAL STATUS
# -----------------------------

print("\n==========================")
print("FINAL SERVER STATUS")
print("==========================")

for s in servers:

    status = "ACTIVE" if s.active else "OFF"

    print(f"{s.name} | Load: {s.load} | Status: {status}")

# -----------------------------
# GRAPH 1
# -----------------------------

plt.figure(figsize=(10,5))

plt.plot(total_loads, marker='o')

plt.title("Average Server Load")

plt.xlabel("Requests")

plt.ylabel("Load")

plt.grid(True)

plt.tight_layout()

plt.show()

# -----------------------------
# GRAPH 2
# -----------------------------

plt.figure(figsize=(10,5))

plt.plot(response_times, marker='o')

plt.title("Response Time")

plt.xlabel("Requests")

plt.ylabel("Time")

plt.grid(True)

plt.tight_layout()

plt.show()