# Background Download Manager

**Module 7 Lab 14: Background Processing with Threads**
Author: Arct Jasper D. Espiritu

## Description
A simulated download manager. The user chooses how many files (1 to 8) to "download." A worker thread processes the files one at a time in the background while the main thread stays active, shows progress, and prints status messages. Downloads are simulated with short pauses so the thread behavior is visible. One file (`backup_corrupt.zip`) fails on purpose to demonstrate error handling.

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`
4. Enter a number from 1 to 8. Choose 4 or more to see the error case.
5. Press **Ctrl+C** at any time to cancel.

## Thread Design
**Main thread:** validates input, creates the queue and worker, starts the worker, reads messages from the queue, displays progress, prints heartbeat messages, and exits cleanly after the worker finishes.

**Worker thread:** receives the list of files, processes them step by step, and sends messages (started, progress, finished, error, done) into a `queue.Queue`.

**Communication:** all progress and results travel through the queue. Messages are plain tuples such as `("progress", "report.pdf", 50)`.

## How the Main Thread Stays Responsive
The main thread never blocks for long. It waits at most 0.25 seconds for a message. If none has arrived, it prints `[Main] Waiting for updates...` with the elapsed time and checks again. This shows that the program is still alive while the worker is busy. Pressing Ctrl+C is also handled immediately.

## Thread-Safety Choices
- No shared lists or variables are written to by both threads
- The worker keeps its own counters (`completed`, `failed`) and sends them through the queue at the end
- `queue.Queue` is built to pass data safely between threads
- A `threading.Event` is the only shared signal. The main thread sets it to request cancellation, and the worker only reads it
- The main thread handles all display and control flow, and the worker only does the work
- `join()` is used so the program exits after the worker has finished

## Error Handling
- Invalid number of files (non-numeric or out of range) is rejected and asked again
- Empty job list is checked before starting
- A failing file is caught inside the worker and skipped, so the other downloads continue
- A catch-all in the worker sends a "fatal" message so the main thread is never left waiting
- If the worker stops unexpectedly, the main thread detects it and exits
- Ctrl+C cancels safely through the stop event

## Reflection
**What did threading improve?**
The program stays responsive while long work runs. Instead of freezing during the downloads, the main thread shows live progress and status messages.

**What risks did threading introduce?**
Threads can cause race conditions if they change the same data at once, and bugs can be hard to repeat. A worker that crashes could also leave the main thread waiting forever. I reduced these risks by using a queue, keeping state inside the worker, and adding a safety net for errors.

**What would you improve next?**
I would add a real cancel option from the menu, use a thread pool to download several files at once, and write the results to a log file.
