# Traffic metrics placeholder
def calculate_metrics(wait_times):
    avg_wait = sum(wait_times)/len(wait_times)
    return {'average_wait_time': avg_wait}

if __name__ == "__main__":
    sample_waits = [10, 20, 15, 5]
    print(calculate_metrics(sample_waits))
