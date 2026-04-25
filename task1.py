"""Task 1: service center request processing with queue.Queue."""

from __future__ import annotations

import random
import time
from dataclasses import dataclass
from queue import Queue


@dataclass
class Request:
    request_id: int
    description: str


def generate_request(request_queue: Queue[Request], request_id: int) -> None:
    """Create a new request and add it to the queue."""
    request = Request(
        request_id=request_id,
        description=f"Request from client #{random.randint(100, 999)}",
    )
    request_queue.put(request)
    print(f"[GENERATED] #{request.request_id}: {request.description}")


def process_request(request_queue: Queue[Request]) -> None:
    """Process one request from the queue."""
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[PROCESSED] #{request.request_id}: {request.description}")
    else:
        print("[INFO] Queue is empty. No requests to process.")


def run_service_center(delay_seconds: float = 1.0) -> None:
    """Main loop that continuously generates and processes requests."""
    request_queue: Queue[Request] = Queue()
    next_request_id = 1
    print("Service center is running. Press Ctrl+C to stop.\n")

    try:
        while True:
            # Generate 0-2 requests every cycle to simulate uneven incoming flow.
            for _ in range(random.randint(0, 2)):
                generate_request(request_queue, next_request_id)
                next_request_id += 1

            process_request(request_queue)
            print(f"[STATE] Requests in queue: {request_queue.qsize()}\n")
            time.sleep(delay_seconds)
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")


if __name__ == "__main__":
    run_service_center()
