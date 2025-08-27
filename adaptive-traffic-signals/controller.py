# RL/optimization logic placeholder
def optimize_traffic_signal(vehicle_counts):
    # Simple heuristic for now
    max_lane = max(vehicle_counts, key=vehicle_counts.get)
    green_time = {lane: 30 if lane == max_lane else 10 for lane in vehicle_counts}
    return green_time

if __name__ == "__main__":
    sample_counts = {'N': 15, 'S': 5, 'E': 8, 'W': 3}
    print(optimize_traffic_signal(sample_counts))
