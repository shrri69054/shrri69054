class Stopwatch:
    def __init__(self, clock):
        self._clock = clock
        self._reset_values()

    def _reset_values(self):
        self._state = "ready"
        self._started_at = 0
        self._lap_time = 0      # current lap time before the last start
        self._laps = []

    def _lap_seconds(self):
        if self._state == "running":
            return self._lap_time + self._clock() - self._started_at
        return self._lap_time

    @staticmethod
    def _format(seconds):
        minutes, seconds = divmod(int(seconds), 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02}:{minutes:02}:{seconds:02}"

    @property
    def state(self):
        return self._state

    @property
    def current_lap(self):
        return self._format(self._lap_seconds())

    @property
    def previous_laps(self):
        return [self._format(lap) for lap in self._laps]

    @property
    def total(self):
        return self._format(sum(self._laps) + self._lap_seconds())

    def start(self):
        if self._state == "running":
            raise RuntimeError("cannot start an already running stopwatch")
        self._started_at = self._clock()
        self._state = "running"

    def stop(self):
        if self._state != "running":
            raise RuntimeError("cannot stop a stopwatch that is not running")
        self._lap_time = self._lap_seconds()
        self._state = "stopped"

    def lap(self):
        if self._state != "running":
            raise RuntimeError("cannot lap a stopwatch that is not running")
        now = self._clock()
        self._laps.append(self._lap_time + now - self._started_at)
        self._lap_time = 0
        self._started_at = now

    def reset(self):
        if self._state != "stopped":
            raise RuntimeError("cannot reset a stopwatch that is not stopped")
        self._reset_values()
    