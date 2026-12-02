import json


def replay(points, end_ts, limit=8, duration_ms=120000, offline_ms=180000):
    first_hot = None
    open_alert = False
    previous = None
    events = []
    for point in sorted(points, key=lambda item: item["ts"]):
        now = point["ts"]
        if previous is not None and now - previous >= offline_ms:
            events.append(["offline", previous + offline_ms])
            events.append(["online", now])
            first_hot = None
        if point["values"]["temperature"] > limit:
            first_hot = now if first_hot is None else first_hot
            if now - first_hot >= duration_ms and not open_alert:
                events.append(["high_temperature", now])
                open_alert = True
        else:
            if open_alert:
                events.append(["normal_temperature", now])
            first_hot, open_alert = None, False
        previous = now
    if previous is not None and end_ts - previous >= offline_ms:
        events.append(["offline", previous + offline_ms])
    return events


if __name__ == "__main__":
    points = [{"ts":t*1000,"values":{"temperature":v}} for t,v in
              [(0,9),(30,7),(60,10),(120,9),(180,9),(210,6)]]
    outcomes = replay(points, 400000)
    assert outcomes == [["high_temperature",180000],["normal_temperature",210000],["offline",390000]]
    print(json.dumps({"device":"coldroom-01","telemetry":points,"events":outcomes},indent=2))
