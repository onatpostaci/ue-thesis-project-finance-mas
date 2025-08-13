# app/utils/metrics.py
import time, psutil, threading, csv, os
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class Sample:
    t: float
    cpu: float
    mem: float

@dataclass
class MetricsRecorder:
    label: str
    sample_interval: float = 0.5
    samples: List[Sample] = field(default_factory=list)
    stages: Dict[str, float] = field(default_factory=dict)
    _stage_stack: List[tuple] = field(default_factory=list)
    _sampler_thread: Optional[threading.Thread] = None
    _stop_flag: bool = False
    _t0_wall: float = 0.0
    _t0_cpu: float = 0.0
    total_wall: float = 0.0
    cpu_time: float = 0.0

    def start(self):
        self._t0_wall = time.time()
        self._t0_cpu = time.process_time()
        self._stop_flag = False
        self._sampler_thread = threading.Thread(target=self._sample_loop, daemon=True)
        self._sampler_thread.start()

    def stop(self):
        self._stop_flag = True
        if self._sampler_thread:
            self._sampler_thread.join()
        self.total_wall = time.time() - self._t0_wall
        self.cpu_time = time.process_time() - self._t0_cpu

    def _sample_loop(self):
        while not self._stop_flag:
            cpu = psutil.cpu_percent(interval=None)
            mem = psutil.virtual_memory().percent
            self.samples.append(Sample(time.time(), cpu, mem))
            time.sleep(self.sample_interval)

    @contextmanager
    def time_block(self, name: str):
        t0 = time.time()
        self._stage_stack.append((name, t0))
        try:
            yield
        finally:
            _, t0 = self._stage_stack.pop()
            self.stages[name] = self.stages.get(name, 0.0) + (time.time() - t0)

    def summary(self) -> Dict:
        avg_cpu = sum(s.cpu for s in self.samples)/len(self.samples) if self.samples else 0.0
        max_cpu = max((s.cpu for s in self.samples), default=0.0)
        avg_mem = sum(s.mem for s in self.samples)/len(self.samples) if self.samples else 0.0
        max_mem = max((s.mem for s in self.samples), default=0.0)
        coord_overhead = max(0.0, self.total_wall - sum(self.stages.values()))
        return {
            "label": self.label,
            "total_wall_sec": round(self.total_wall, 3),
            "coordinator_cpu_time_sec": round(self.cpu_time, 3),
            "coordination_overhead_sec": round(coord_overhead, 3),
            "avg_cpu_percent": round(avg_cpu, 2),
            "max_cpu_percent": round(max_cpu, 2),
            "avg_mem_percent": round(avg_mem, 2),
            "max_mem_percent": round(max_mem, 2),
            "stages_sec": {k: round(v, 3) for k, v in self.stages.items()},
            "samples": [{"t": s.t, "cpu": s.cpu, "mem": s.mem} for s in self.samples],
        }

    def to_csv(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # stage summary
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["label", "total_wall_sec", "coordinator_cpu_time_sec",
                        "coordination_overhead_sec", "avg_cpu_percent",
                        "max_cpu_percent", "avg_mem_percent", "max_mem_percent"])
            s = self.summary()
            w.writerow([s["label"], s["total_wall_sec"], s["coordinator_cpu_time_sec"],
                        s["coordination_overhead_sec"], s["avg_cpu_percent"], s["max_cpu_percent"],
                        s["avg_mem_percent"], s["max_mem_percent"]])
        # per-stage times
        stages_path = path.replace(".csv", "_stages.csv")
        with open(stages_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["stage", "sec"])
            for k, v in self.stages.items():
                w.writerow([k, round(v, 3)])
        # timeline samples
        samples_path = path.replace(".csv", "_timeline.csv")
        with open(samples_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t_epoch", "cpu_percent", "mem_percent"])
            for s in self.samples:
                w.writerow([int(s.t), s.cpu, s.mem])