"""Module 7 Lab 14 - Background Processing with Threads

A simulated download manager. A worker thread "downloads" files in the
background and sends progress messages through a queue.Queue. The main
thread stays responsive: it reads the queue, shows progress, and prints
a heartbeat message whenever no update has arrived.
"""
import queue
import threading
import time

# (file name, size in MB) - sizes control how long each simulated download takes
FILES = [
    ("report.pdf", 3),
    ("photos.zip", 5),
    ("notes.txt", 2),
    ("backup_corrupt.zip", 4),   # this one fails on purpose (error handling demo)
    ("video_clip.mp4", 6),
    ("data.csv", 3),
    ("slides.pptx", 4),
    ("archive.tar", 5),
]
STEPS_PER_FILE = 4
POLL_TIMEOUT = 0.25  # how long the main thread waits for a message


# ---------- Worker thread ----------
def download_worker(jobs, messages, stop_event):
    """Runs in the background. Talks to the main thread ONLY through the queue."""
    completed = 0
    failed = 0
    try:
        for number, (name, size) in enumerate(jobs, start=1):
            if stop_event.is_set():
                messages.put(("cancelled", completed, failed))
                return
            messages.put(("start", number, len(jobs), name))
            try:
                for step in range(1, STEPS_PER_FILE + 1):
                    time.sleep(size * 0.15)          # simulate work
                    if name.endswith("corrupt.zip") and step == 2:
                        raise IOError("file is corrupted")
                    messages.put(("progress", name, step * 100 // STEPS_PER_FILE))
                completed += 1
                messages.put(("finished", name))
            except IOError as e:
                failed += 1
                messages.put(("error", name, str(e)))
        messages.put(("done", completed, failed))
    except Exception as e:  # safety net so the main thread is never left waiting
        messages.put(("fatal", str(e)))


# ---------- Main thread helpers ----------
def get_file_count():
    """Ask how many files to download (1 to 8), validating the input."""
    while True:
        value = input(f"How many files should be downloaded? (1-{len(FILES)}): ").strip()
        if value.isdigit() and 1 <= int(value) <= len(FILES):
            return int(value)
        print(f"Please enter a number from 1 to {len(FILES)}.")


def progress_bar(percent):
    filled = percent // 10
    return "[" + "#" * filled + "-" * (10 - filled) + f"] {percent}%"


def handle_message(msg):
    """Display one message from the worker. Returns True when work is over."""
    kind = msg[0]
    if kind == "start":
        _, number, total, name = msg
        print(f"\n[Worker] Started file {number} of {total}: {name}")
    elif kind == "progress":
        _, name, percent = msg
        print(f"[Worker] {name} {progress_bar(percent)}")
    elif kind == "finished":
        print(f"[Worker] Completed {msg[1]}")
    elif kind == "error":
        print(f"[Worker] ERROR on {msg[1]}: {msg[2]} (skipping)")
    elif kind == "done":
        print(f"\n[Worker] Finished. {msg[1]} succeeded, {msg[2]} failed.")
        return True
    elif kind == "cancelled":
        print(f"\n[Worker] Cancelled. {msg[1]} succeeded, {msg[2]} failed.")
        return True
    elif kind == "fatal":
        print(f"\n[Worker] Unexpected error: {msg[1]}")
        return True
    return False


# ---------- Main program flow ----------
def main():
    print("=== Background Download Manager ===")
    jobs = FILES[:get_file_count()]
    if not jobs:  # empty job list check
        print("No files to download.")
        return

    messages = queue.Queue()          # safe way to pass data between threads
    stop_event = threading.Event()    # lets the main thread ask the worker to stop
    worker = threading.Thread(
        target=download_worker, args=(jobs, messages, stop_event), daemon=True
    )

    print(f"\nStarting {len(jobs)} download(s) in a background thread...")
    print("(Press Ctrl+C to cancel)")
    start_time = time.time()
    worker.start()

    try:
        finished = False
        while not finished:
            try:
                msg = messages.get(timeout=POLL_TIMEOUT)
                finished = handle_message(msg)
            except queue.Empty:
                # No message yet: the main thread is still alive and responsive
                print(f"[Main] Waiting for updates... ({time.time() - start_time:.1f}s)")
                if not worker.is_alive() and messages.empty():
                    print("[Main] Worker stopped unexpectedly.")
                    break
    except KeyboardInterrupt:
        print("\n[Main] Cancel requested. Asking the worker to stop...")
        stop_event.set()
        worker.join(timeout=5)

    worker.join(timeout=5)
    print(f"\nAll done in {time.time() - start_time:.1f} seconds. Goodbye!")


if __name__ == "__main__":
    main()
